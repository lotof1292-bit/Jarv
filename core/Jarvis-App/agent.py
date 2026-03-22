import os
import subprocess
import time
import socket

def get_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(('8.8.8.8', 1))
        IP = s.getsockname()[0]
    except Exception:
        IP = '127.0.0.1'
    finally:
        s.close()
    return IP

print(f"[*] Jarvis-Body Agent Iniciado en {get_ip()}")
print("[*] Conectando con el Núcleo...")

SERVER_URL = "http://100.91.61.45:5000/report?id=Redmi12"

while True:
    try:
        import urllib.request
        with urllib.request.urlopen(SERVER_URL) as response:
            print(f"[*] Corazón de Jarvis-Body latiendo: {response.read().decode()}")
    except Exception as e:
        print(f"[!] Error de conexión con 100.91.61.45: {e}")
    
    time.sleep(30)


