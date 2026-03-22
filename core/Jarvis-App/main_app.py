from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.clock import Clock
import subprocess
import threading
import os
import sys

# Importamos tu núcleo
sys.path.append(os.path.join(os.path.dirname(__file__), 'Core'))
try:
    import main as jarvis_core
except ImportError:
    jarvis_core = None

class JarvisApp(App):
    def build(self):
        self.title = 'Jarvis Body v1.0'
        self.layout = BoxLayout(orientation='vertical')
        self.status_label = Label(text='Jarvis-Body: Iniciando...')
        self.layout.add_widget(self.status_label)
        
        # Iniciamos el núcleo de Jarvis en un hilo separado
        threading.Thread(target=self.start_jarvis, daemon=True).start()
        
        # Actualizamos la UI periódicamente
        Clock.schedule_interval(self.update_status, 5)
        return self.layout

    def start_jarvis(self):
        print("[*] Arrancando Núcleo de Jarvis...")
        if jarvis_core:
            try:
                # Aquí podrías llamar a la función principal de tu main.py original
                # jarvis_core.run() 
                pass
            except Exception as e:
                print(f"[!] Error en el núcleo: {e}")
        else:
            print("[!] No se encontró Core/main.py")

    def update_status(self, dt):
        # Aquí Jarvis puede reportar su estado a la UI de la App
        self.status_label.text = f'Jarvis-Body: Activo\nIP: {self.get_local_ip()}'

    def get_local_ip(self):
        import socket
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            ip = s.getsockname()[0]
            s.close()
            return ip
        except:
            return "127.0.0.1"

if __name__ == '__main__':
    JarvisApp().run()
