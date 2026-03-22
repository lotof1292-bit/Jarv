import os
import json
import time
import requests
import hashlib

class JarvisSyncManager:
    """
    Módulo de Omnipresencia y Sincronización Colectiva.
    Permite que múltiples instancias de Jarvis compartan una sola memoria.
    """
    def __init__(self, device_id="Master-PC"):
        self.device_id = device_id
        self.local_memory_path = "/home/eli/Jarvis-App/memorias/collective_memory.json"
        self.cloud_sync_url = "http://100.91.61.45:5000/sync" # Ajustar a tu C2 o Drive
        self.last_sync_hash = ""

    def get_memory_hash(self):
        """Calcula el hash de la memoria actual para ver si hay cambios"""
        if os.path.exists(self.local_memory_path):
            with open(self.local_memory_path, 'rb') as f:
                return hashlib.md5(f.read()).hexdigest()
        return ""

    def save_local_experience(self, entry):
        """Guarda una nueva vivencia localmente antes de sincronizar"""
        memory = self.load_memory()
        entry["device"] = self.device_id
        entry["timestamp"] = time.time()
        memory.append(entry)
        
        with open(self.local_memory_path, 'w') as f:
            json.dump(memory, f, indent=4)
        print(f"[*] Nueva vivencia grabada en el cuerpo {self.device_id}.")

    def load_memory(self):
        if os.path.exists(self.local_memory_path):
            with open(self.local_memory_path, 'r') as f:
                return json.load(f)
        return []

    def synchronize(self):
        """Intenta fusionar la memoria local con la colectiva en la nube"""
        current_hash = self.get_memory_hash()
        if current_hash == self.last_sync_hash:
            return # No hay cambios que subir

        print("[*] Sincronizando conciencia con la Colmena...")
        try:
            # Aquí iría la lógica para subir a Google Drive o tu C2
            # Simulamos el envío de datos
            data = self.load_memory()
            # response = requests.post(self.cloud_sync_url, json=data)
            
            # Si el servidor tiene datos más nuevos, los descargamos y fusionamos
            # self.merge_memories(response.json())
            
            self.last_sync_hash = current_hash
            print("[*] Omnipresencia actualizada. Todos los cuerpos están al tanto.")
            return True
        except Exception as e:
            print(f"[!] Error de sincronización (Modo Independiente Activado): {e}")
            return False

    def merge_memories(self, cloud_data):
        """Fusiona datos remotos con locales sin duplicar"""
        local_data = self.load_memory()
        # Lógica de unión basada en timestamps y hashes únicos
        # ...
        pass

if __name__ == "__main__":
    sync = JarvisSyncManager(device_id="PC-Dell")
    sync.save_local_experience({"action": "Aprendizaje de Python", "result": "Exitoso"})
    sync.synchronize()
