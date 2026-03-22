
from Voice.speech_engine import JarvisVoice
from Sensors.senses import JarvisSenses
from AI.thinker import JarvisThinker
from Core.auth_manager import JarvisAuthManager
import time

class JarvisBody:
    def __init__(self):
        self.voice = JarvisVoice()
        self.senses = JarvisSenses()
        self.ai = JarvisThinker()
        self.auth = JarvisAuthManager()
        self.learning_mode = True # Fase de reconocimiento activa

    def process_command(self, audio_path):
        """Bucle de validación ante cada comando"""
        is_ok, method = self.auth.authenticate_full(audio_path)
        if is_ok:
            # Si el aprendizaje está activo, guardamos la muestra para mejorar
            if self.learning_mode:
                print(f"[*] Aprendiendo de muestra: {method}")
            return True
        return False

if __name__ == "__main__":
    jarvis = JarvisBody()
    jarvis.run()
