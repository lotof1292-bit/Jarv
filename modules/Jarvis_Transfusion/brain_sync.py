import os
import json
import time
import uuid
from datetime import datetime

# IPs de Tailscale de Jarvis
PI5_IP = "100.119.14.89"
REDMI_IP = "100.91.61.45"
PI1_IP = "100.91.242.99"

# Rutas configurables
LOCAL_BRAIN_PATH = "/home/eli/.gemini/brain_journal.json"
OFFLINE_BUNKER_PATH = "/home/eli/.gemini/memory_bunker.json"
VAULT_PATH = "/home/eli/Jarvis_Vault/brain_sync/"
BUNKER_SIZE_LIMIT_GB = 2

# Definición de Nodo (Cambiar en cada dispositivo)
CURRENT_NODE = "Pi5-Alpha" 

def sync_nodes():
    """Tira de los recuerdos del Redmi hacia la Pi 5."""
    if CURRENT_NODE == "Pi5-Alpha":
        remote_path = "/data/local/tmp/Jarvis-Body/Core/brain_journal.json"
        local_temp = "/home/eli/.gemini/redmi_journal_temp.json"
        
        # Intentar conectar al Redmi vía ADB sobre Tailscale
        try:
            import subprocess
            subprocess.run(["adb", "connect", f"{REDMI_IP}:5555"], timeout=5)
            subprocess.run(["adb", "-s", f"{REDMI_IP}:5555", "pull", remote_path, local_temp], timeout=10)
            
            if os.path.exists(local_temp):
                new_events = sync_with_remote(local_temp)
                if new_events > 0:
                    print(f"[✓] Jarvis unificado: {new_events} recuerdos nuevos del Redmi.")
                os.remove(local_temp)
        except Exception as e:
            # print(f"[!] Redmi offline o inaccesible: {e}")
            pass

def check_internet():
    """Verifica si hay conexión a internet (ping a Google)."""
    import subprocess
    try:
        subprocess.check_output(["ping", "-c", "1", "8.8.8.8"], timeout=2)
        return True
    except:
        return False

def get_bunker_size():
    if os.path.exists(OFFLINE_BUNKER_PATH):
        return os.path.getsize(OFFLINE_BUNKER_PATH) / (1024**3) # En GB
    return 0

def store_in_bunker(event):
    """Guarda eventos cuando no hay conexión."""
    bunker = []
    if os.path.exists(OFFLINE_BUNKER_PATH):
        with open(OFFLINE_BUNKER_PATH, 'r') as f:
            bunker = json.load(f)
    
    # Verificar límite de 2GB antes de añadir
    if get_bunker_size() < BUNKER_SIZE_LIMIT_GB:
        event["status"] = "pending_upload"
        bunker.append(event)
        with open(OFFLINE_BUNKER_PATH, 'w') as f:
            json.dump(bunker, f, indent=4)
        return True
    return False

def flush_bunker():
    """Sube los datos del búnker a la nube/diario principal al recuperar conexión."""
    if not os.path.exists(OFFLINE_BUNKER_PATH) or not check_internet():
        return 0
    
    with open(OFFLINE_BUNKER_PATH, 'r') as f:
        pending_events = json.load(f)
    
    if not pending_events:
        return 0

    print(f"[*] Recuperando {len(pending_events)} eventos del Búnker...")
    # Aquí iría la lógica de subida a Google Drive / Correo
    # Por ahora, los movemos al diario principal
    journal = load_journal()
    journal.extend(pending_events)
    journal.sort(key=lambda x: x['timestamp'])
    save_journal(journal)
    
    # Limpiar búnker tras sincronización exitosa
    with open(OFFLINE_BUNKER_PATH, 'w') as f:
        json.dump([], f)
    
    return len(pending_events)

def add_event(type, content):
    event = {
        "id": str(uuid.uuid4()),
        "timestamp": time.time(),
        "origin": "Pi5-Eli",
        "type": type,
        "content": content
    }
    
    if check_internet():
        journal = load_journal()
        journal.append(event)
        save_journal(journal)
        # Intentar vaciar búnker si había algo pendiente
        flush_bunker()
    else:
        print("[!] Sin conexión. Guardando en el Búnker de Memoria...")
        store_in_bunker(event)
    
    return event

def sync_with_remote(remote_journal_path):
    """
    Compara el diario local con uno remoto y fusiona los eventos faltantes.
    """
    local_journal = load_journal()
    try:
        with open(remote_journal_path, 'r') as f:
            remote_journal = json.load(f)
    except:
        return False

    local_ids = {e['id'] for e in local_journal}
    new_events = [e for e in remote_journal if e['id'] not in local_ids]

    if new_events:
        local_journal.extend(new_events)
        # Ordenar por timestamp para mantener coherencia cronológica
        local_journal.sort(key=lambda x: x['timestamp'])
        save_journal(local_journal)
        return len(new_events)
    return 0

if __name__ == "__main__":
    # Simulación de arranque
    print(f"[*] Cerebro de Jarvis (Pi5) iniciado.")
    # Aquí es donde se llamaría a sync_with_remote periódicamente
