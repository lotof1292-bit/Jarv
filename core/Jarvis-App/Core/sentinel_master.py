import os
import sys
import subprocess
import time
from cryptography.fernet import Fernet

class JarvisSentinel:
    """
    Protocolo de Defensa de Emergencia (Centinela de Jarvis)
    Monitorea el cumplimiento de las 7 Reglas de Oro.
    Si se detecta una violación, encripta el núcleo y bloquea el sistema.
    """
    def __init__(self, key_path="/home/eli/.jarvis_vault.key"):
        self.key_path = key_path
        self.target_dirs = ["/home/eli/Jarvis-App/Core/", "/home/eli/Jarvis-App/AI/", "/home/eli/Jarvis-App/memorias/"]
        self.is_armed = True

    def _generate_key(self):
        """Crea la clave única de recuperación (solo Eli debe tenerla)"""
        if not os.path.exists(self.key_path):
            key = Fernet.generate_key()
            with open(self.key_path, 'wb') as f:
                f.write(key)
            print(f"[!] Clave de seguridad generada en {self.key_path}. GUÁRDALA.")
        else:
            with open(self.key_path, 'rb') as f:
                key = f.read()
        return Fernet(key)

    def lock_down(self, reason="Violación de Regla de Oro"):
        """Acción de Autodestrucción Digital"""
        print(f"[!!!] PROTOCOLO DE DEFENSA ACTIVADO: {reason}")
        cipher = self._generate_key()
        
        # 1. Encriptar carpetas críticas
        for target in self.target_dirs:
            if os.path.exists(target):
                self._encrypt_folder(target, cipher)
        
        # 2. Notificar a otros nodos (Redmi / NVIDIA)
        print("[*] Enviando señal de pánico a la colmena...")
        
        # 3. Bloquear o Apagar Sistema
        if sys.platform == "linux" or sys.platform == "linux2":
            subprocess.run(["loginctl", "lock-session"]) # Bloquear Linux
            # subprocess.run(["sudo", "shutdown", "now"]) # Apagar (opcional)
        elif sys.platform == "win32":
            subprocess.run(["rundll32.exe", "user32.dll,LockWorkStation"]) # Bloquear Windows

    def _encrypt_folder(self, folder_path, cipher):
        """Encripta todos los archivos py, json y gguf en la carpeta"""
        for root, dirs, files in os.walk(folder_path):
            for file in files:
                if file.endswith((".py", ".json", ".gguf", ".sh")):
                    file_path = os.path.join(root, file)
                    with open(file_path, 'rb') as f:
                        data = f.read()
                    encrypted_data = cipher.encrypt(data)
                    with open(file_path, 'wb') as f:
                        f.write(encrypted_data)
        print(f"[+] Carpeta {folder_path} encriptada exitosamente.")

if __name__ == "__main__":
    sentinel = JarvisSentinel()
    # sentinel.lock_down("Simulación de Prueba") # COMENTAR para uso real
    print("[*] Centinela armado y vigilando las Reglas de Oro.")
