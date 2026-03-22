
import json
import time

class JarvisSwarmIntelligence:
    """Módulo de Inteligencia Colectiva y Alertas de Conducción"""
    def __init__(self):
        self.reports_db = "/home/eli/Jarvis-Body/Skills/swarm_reports.json"
        self.min_confidence = 2 # Mínimo de usuarios que deben reportar algo para que sea 'Verificado'

    def add_report(self, user_id, type, lat, lon):
        """Añade un aviso del enjambre (Vía C2 o App Directa)"""
        new_report = {
            "timestamp": time.time(),
            "user": user_id,
            "tipo": type, # tope, policia, bache, trafico
            "lat": lat,
            "lon": lon,
            "weight": 1
        }
        reports = self.load_reports()
        # Lógica de fusión: Si el reporte está en el mismo sitio, subimos el peso
        found = False
        for r in reports:
            if r['tipo'] == type and abs(r['lat'] - lat) < 0.001 and abs(r['lon'] - lon) < 0.001:
                r['weight'] += 1
                found = True
                break
        if not found:
            reports.append(new_report)
        
        self.save_reports(reports)
        return f"[+] Reporte de {type} registrado. Confianza: {next((r['weight'] for r in reports if r['lat'] == lat), 1)}"

    def get_nearby_alerts(self, my_lat, my_lon):
        """Filtra alertas en un radio de 1km para avisar al conductor"""
        reports = self.load_reports()
        alerts = [r for r in reports if abs(r['lat'] - my_lat) < 0.01 and abs(r['lon'] - my_lon) < 0.01 and r['weight'] >= self.min_confidence]
        return alerts

    def load_reports(self):
        try:
            with open(self.reports_db, 'r') as f: return json.load(f)
        except: return []

    def save_reports(self, reports):
        with open(self.reports_db, 'w') as f: json.dump(reports, f, indent=4)

if __name__ == "__main__":
    swarm = JarvisSwarmIntelligence()
    # Simulación de reportes colectivos
    swarm.add_report("user1", "tope", 25.67, -100.31)
    swarm.add_report("user2", "tope", 25.67, -100.31) # Verificado!
    print(f"[*] Alertas próximas: {swarm.get_nearby_alerts(25.67, -100.31)}")
