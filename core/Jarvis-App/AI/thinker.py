
import os
import sys
import requests
import json

# Intentamos importar llama_cpp para el modo local
try:
    from llama_cpp import Llama
except ImportError:
    Llama = None

class JarvisThinker:
    """
    Módulo de Pensamiento Híbrido (Local + Nube Privada)
    Prioridad 1: Servidor NVIDIA (Potencia Máxima)
    Prioridad 2: Modelo Local (Supervivencia Offline)
    """
    def __init__(self, model_path=None, remote_url="http://192.168.1.100:8000"):
        # Configuración Local
        if model_path:
            self.model_path = model_path
        else:
            self.model_path = "/data/local/tmp/Jarvis-Body/AI/phi3-mini-4k-instruct.q4.gguf"
        
        # Configuración Remota (PC NVIDIA)
        self.remote_url = remote_url
        self.use_remote = True
        
        self.llm = None
        self.system_prompt = "Eres Jarvis, una IA asistente avanzada y leal ejecutándose en modo híbrido."

    def load_model(self):
        """Intenta cargar el cerebro local como respaldo"""
        if not os.path.exists(self.model_path):
            print(f"[!] Modelo local no encontrado en {self.model_path}")
            return False

        if Llama:
            try:
                print(f"[*] Cargando cerebro de respaldo (Phi-3): {os.path.basename(self.model_path)}...")
                self.llm = Llama(
                    model_path=self.model_path,
                    n_ctx=2048,
                    n_threads=4,
                    verbose=False
                )
                print("[*] Cerebro local listo.")
                return True
            except Exception as e:
                print(f"[!] Error cargando modelo local: {e}")
                return False
        return False

    def think(self, prompt, max_tokens=128):
        """
        Decide si pensar en la Nube Privada (NVIDIA) o Localmente (CPU).
        """
        # 1. Intento Remoto (Alta Potencia)
        if self.use_remote:
            try:
                response = requests.post(
                    f"{self.remote_url}/think",
                    json={"prompt": prompt, "max_tokens": max_tokens},
                    timeout=5 # Si tarda más de 5s, asumimos desconexión
                )
                if response.status_code == 200:
                    print("[*] Pensamiento procesado por NÚCLEO NVIDIA.")
                    return response.json()["response"]
            except requests.RequestException:
                print("[!] Servidor NVIDIA no disponible. Cambiando a modo local.")
        
        # 2. Fallback Local (Supervivencia)
        full_prompt = f"<|system|>\n{self.system_prompt}<|end|>\n<|user|>\n{prompt}<|end|>\n<|assistant|>\n"
        
        if self.llm:
            output = self.llm(
                full_prompt,
                max_tokens=max_tokens,
                stop=["<|end|>", "User:", "\n"],
                echo=False
            )
            return output['choices'][0]['text'].strip()
        else:
            return f"[Simulación] Procesando: '{prompt}'. (Sin conexión al Servidor NVIDIA ni Modelo Local)"

if __name__ == "__main__":
    brain = JarvisThinker()
    # brain.load_model()
    print(brain.think("Hola Jarvis, repórtate."))
