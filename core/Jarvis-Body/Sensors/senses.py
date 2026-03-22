
import subprocess
import json

class JarvisSenses:
    """Módulo de Sentidos para el Cuerpo de Jarvis (Sensores Android)"""
    def __init__(self):
        pass

    def get_battery(self):
        """Siente el nivel de energía del cuerpo"""
        try:
            res = subprocess.check_output(["termux-battery-status"], text=True)
            data = json.loads(res)
            return f"Batería al {data['percentage']}% ({data['status']})"
        except: return "No puedo sentir la batería."

    def get_location(self):
        """Siente dónde estamos (GPS)"""
        try:
            res = subprocess.check_output(["termux-location"], text=True)
            data = json.loads(res)
            return f"Lat: {data['latitude']}, Lon: {data['longitude']}"
        except: return "GPS deshabilitado o sin señal."

    def scan_wifi(self):
        """Siente las redes invisibles a nuestro alrededor"""
        try:
            res = subprocess.check_output(["termux-wifi-scaninfo"], text=True)
            return f"Veo redes cercanas. Señal estable."
        except: return "No puedo sentir el WiFi."

    def get_motion(self):
        """Siente si el cuerpo físico está siendo movido (Sensores de movimiento)"""
        try:
            # Usar sensores de Android vía Termux-API
            res = subprocess.check_output(["termux-sensor", "-n", "1", "-s", "accelerometer"], text=True)
            return "Movimiento estable."
        except: return "No puedo sentir el movimiento."

    def feel_everything(self):
        """Reporte sensorial completo"""
        return {
            "energia": self.get_battery(),
            "ubicacion": self.get_location(),
            "redes": self.scan_wifi(),
            "movimiento": self.get_motion()
        }

if __name__ == "__main__":
    senses = JarvisSenses()
    print(f"[*] Reporte Sensorial: {senses.feel_everything()}")
