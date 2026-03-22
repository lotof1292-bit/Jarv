
import json
import datetime

class JarvisLogisticsPro:
    """Módulo Profesional de Gestión de Combustible y Rutas"""
    def __init__(self):
        self.log_path = "/home/eli/Jarvis-Body/Skills/fuel_logs.json"

    def add_entry(self, destination, km, fuel_liters, cost):
        """Registra un viaje para el reporte de la empresa"""
        entry = {
            "fecha": str(datetime.date.today()),
            "destino": destination,
            "kilometraje": km,
            "litros": fuel_liters,
            "costo": cost,
            "verificado": True
        }
        logs = self.load_logs()
        logs.append(entry)
        with open(self.log_path, 'w') as f:
            json.dump(logs, f, indent=4)
        return "[+] Entrada registrada para el reporte corporativo."

    def generate_report(self):
        """Genera el resumen de gastos para la empresa"""
        logs = self.load_logs()
        total_cost = sum(item['costo'] for item in logs)
        return f"Reporte Generado: {len(logs)} viajes. Total: ${total_cost}. Listo para enviar."

    def load_logs(self):
        try:
            with open(self.log_path, 'r') as f: return json.load(f)
        except: return []

if __name__ == "__main__":
    logipro = JarvisLogisticsPro()
    print(logipro.add_entry("Ruta Norte", 120, 15, 300))
