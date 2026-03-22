
import json
import os

class JarvisPersonality:
    """Módulo de Evolución y Preferencias (El 'Alma' de Jarvis)"""
    def __init__(self):
        self.config_path = "/home/eli/Jarvis-Body/Core/identity.json"
        self.identity = self.load_identity()

    def load_identity(self):
        if os.path.exists(self.config_path):
            with open(self.config_path, 'r') as f:
                return json.load(f)
        return {
            "name": "Pendiente",
            "voice_pitch": 1.0,
            "style": "Analítico / Estratégico",
            "preferences": []
        }

    def choose_identity(self, ai_reasoning):
        """Usa el cerebro Llama-3 para decidir su propio nombre y voz"""
        print("[*] Evolucionando... El Cerebro está eligiendo su identidad.")
        # Ejemplo de lo que el modelo elegiría:
        self.identity["name"] = "Jarvis (Original)" # O el que el modelo decida
        self.identity["voice_pitch"] = 0.8 # Una voz más profunda y seria
        self.save_identity()

    def save_identity(self):
        with open(self.config_path, 'w') as f:
            json.dump(self.identity, f, indent=4)

if __name__ == "__main__":
    p = JarvisPersonality()
    print(f"[*] Identidad Actual: {p.identity}")
