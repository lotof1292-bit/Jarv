
import http.server
import socketserver
import json
import os
from datetime import datetime

PORT = 9999
REGISTRY_FILE = "dispositivos_conquistados.json"

class ConquestHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/register':
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            try:
                device_info = json.loads(post_data.decode('utf-8'))
                device_info['first_seen'] = datetime.utcnow().isoformat()
                
                hostname = device_info.get('hostname', 'desconocido')
                ip = device_info.get('ip', 'N/A')
                
                print(f"
[+] ¡CONQUISTA EXITOSA!")
                print(f"    -> Nuevo dispositivo detectado: {hostname} ({ip})")
                
                self.store_device(device_info)
                
                self.send_response(200)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(b'Registro exitoso.')
                
            except json.JSONDecodeError:
                self.send_response(400)
                self.end_headers()
                self.wfile.write(b'Error: JSON malformado.')
        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(b'Ruta no encontrada.')

    def store_device(self, device_info):
        """Almacena la información del dispositivo en el registro JSON."""
        devices = []
        if os.path.exists(REGISTRY_FILE):
            with open(REGISTRY_FILE, 'r') as f:
                try:
                    devices = json.load(f)
                except json.JSONDecodeError:
                    pass  # El archivo está corrupto o vacío
        
        # Evitar duplicados basados en el hostname
        if not any(d.get('hostname') == device_info.get('hostname') for d in devices):
            devices.append(device_info)
            with open(REGISTRY_FILE, 'w') as f:
                json.dump(devices, f, indent=4)
            print(f"    -> {hostname} ha sido añadido al registro de dispositivos.")
        else:
            print(f"    -> {hostname} ya estaba en el registro. Actualizando información si es necesario.")


with socketserver.TCPServer(("", PORT), ConquestHandler) as httpd:
    print(f"[*] Cerebro de Jarvis escuchando en el puerto {PORT} para nuevas conquistas...")
    httpd.serve_forever()
