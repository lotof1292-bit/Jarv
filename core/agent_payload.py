
import os
import socket
import subprocess
import json
import urllib.request

def get_system_info():
    """Recopila información básica del sistema."""
    hostname = socket.gethostname()
    # Ejecuta un comando para obtener la IP local de una manera más robusta
    try:
        ip_output = subprocess.check_output("ip route get 1 | awk '{print $NF;exit}'", shell=True).decode().strip()
    except Exception:
        # Fallback a un método más simple si el anterior falla
        ip_output = socket.gethostbyname(hostname)

    return {
        "hostname": hostname,
        "ip": ip_output,
        "os": os.uname().sysname,
        "user": os.getlogin(),
    }

def call_home(brain_ip, brain_port, info):
    """Envía la información del sistema al servidor cerebral."""
    url = f"http://{brain_ip}:{brain_port}/register"
    data = json.dumps(info).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'})
    try:
        with urllib.request.urlopen(req) as response:
            if response.status == 200:
                print("Conquista exitosa. Agente registrado en el cerebro.")
            else:
                print(f"Error en el registro: {response.status}")
    except Exception as e:
        print(f"No se pudo conectar con el cerebro: {e}")

if __name__ == "__main__":
    # La IP y el puerto del cerebro de Jarvis deben ser reemplazados por los reales
    # Este es un placeholder.
    BRAIN_IP = "100.91.61.45"  # IP del servidor donde corre Jarvis-Brain
    BRAIN_PORT = 9999          # Puerto del receptor
    
    system_info = get_system_info()
    call_home(BRAIN_IP, BRAIN_PORT, system_info)
