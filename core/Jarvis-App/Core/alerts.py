
import os
import requests

class JarvisSilentAlert:
    """Módulo de Alerta de Pánico Silenciosa (Redmi -> C2)"""
    def __init__(self):
        self.c2_url = "http://10.128.0.38:5000/alert" # Tu IP de Dashboard
        self.panic_token = "DIXIE_PANIC_911"

    def trigger_silent_panic(self, reason):
        """Envía una señal de alerta al PC sin que el móvil reaccione"""
        print(f"[!] Disparando Alerta Silenciosa: {reason}")
        try:
            # Notificación invisible al C2
            payload = {"token": self.panic_token, "reason": reason, "device": "Redmi_Note_12_Pro"}
            requests.post(self.c2_url, json=payload, timeout=1)
        except:
            # Si no hay internet, guardar la alerta para enviarla después
            pass

if __name__ == "__main__":
    alert = JarvisSilentAlert()
    alert.trigger_silent_panic("Movimiento no autorizado detectado en reposo.")
