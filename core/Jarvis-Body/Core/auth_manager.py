
from Sensors.voice_id import JarvisVoiceID
from Sensors.vision_id import JarvisVisionID
import time

class JarvisAuthManager:
    """Orquestador de la Cadena de Confianza Escalonada"""
    def __init__(self):
        self.voice = JarvisVoiceID()
        self.vision = JarvisVisionID()
        self.MASTER_PASSWORD = "DiXie"

    def authenticate_full(self, audio_path):
        """Ejecuta la secuencia 1 -> 2 -> 3"""
        # 1. PRUEBA DE VOZ
        if self.voice.analyze_tone(audio_path):
            return True, "VOZ_CONFIRMADA"

        # 2. PRUEBA VISUAL (Si la voz falla o duda)
        print("[!] Voz no reconocida. Iniciando Paso 2: Reconocimiento Visual...")
        if self.vision.capture_and_verify():
            return True, "VISUAL_CONFIRMADO"

        # 3. PRUEBA DE CLAVE (Si todo lo anterior falla)
        print("[!] Biometría fallida. Iniciando Paso 3: Clave DiXie...")
        # Aquí se pediría el input de texto o voz para la clave
        return False, "REQUERIDA_CLAVE_DIXIE"

    def emergency_stop(self):
        """COMANDO DE DETENCIÓN INMEDIATA"""
        print("[!!!] DETENCIÓN DE EMERGENCIA DISPARADA [!!!]")
        # Matar procesos, limpiar RAM y bloquear archivos
        import sys
        sys.exit(0)

if __name__ == "__main__":
    auth = JarvisAuthManager()
    print("[+] Orquestador de Identidad: ONLINE")
