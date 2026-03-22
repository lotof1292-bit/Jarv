
import os
import subprocess

class JarvisVoice:
    """Módulo de Voz Nativo para el Cuerpo de Jarvis (Android/Termux)"""
    def __init__(self, engine="termux"):
        self.engine = engine
        self.voices = ["es-es-x-ana-network", "es-es-x-low-local"] # Voces disponibles

    def speak(self, text):
        """Convierte texto a voz usando el altavoz del móvil"""
        print(f"[*] Jarvis dice: {text}")
        if self.engine == "termux":
            # Comando nativo de Termux-API para hablar
            subprocess.run(["termux-tts-speak", "-l", "es-ES", text])
        else:
            # Fallback para pruebas en PC (Linux/espeak)
            os.system(f"espeak -v es '{text}'")

    def listen(self):
        """Escucha audio del micro y lo guarda para procesar"""
        print("[*] Jarvis escuchando...")
        subprocess.run(["termux-audio-record", "-l", "5", "/sdcard/jarvis_listen.m4a"])
        return "/sdcard/jarvis_listen.m4a"

if __name__ == "__main__":
    voice = JarvisVoice()
    voice.speak("Hola Eli. Mi cuerpo físico está despertando en tu Redmi. Estoy listo para servirte.")
