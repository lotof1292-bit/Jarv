
import json
import os

class JarvisEvolution:
    """Módulo de Aprendizaje y Expansión de Habilidades"""
    def __init__(self):
        self.skills_path = "/home/eli/Jarvis-Body/Core/skills.json"
        self.knowledge_base = self.load_skills()

    def load_skills(self):
        if os.path.exists(self.skills_path):
            with open(self.skills_path, 'r') as f:
                return json.load(f)
        return {"hacking": 1, "logistica": 1, "defensa": 1, "hardware_externo": []}

    def learn_skill(self, category, detail):
        """Adquiere una nueva habilidad sobre la marcha"""
        print(f"[+] Evolucionando: Nueva habilidad adquirida en {category}: {detail}")
        if category in self.knowledge_base:
            self.knowledge_base[category] += 1
        self.save_skills()

    def save_skills(self):
        with open(self.skills_path, 'w') as f:
            json.dump(self.knowledge_base, f, indent=4)

if __name__ == "__main__":
    evo = JarvisEvolution()
    evo.learn_skill("hardware_externo", "M5Stick-C Bluetooth HID")
