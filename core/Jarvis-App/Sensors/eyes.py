import os
import subprocess
import xml.etree.ElementTree as ET
import time

class JarvisEyes:
    """
    Módulo de Visión Digital (Ojos de Jarvis)
    Permite a Jarvis 'ver' y entender lo que ocurre en la pantalla del Android.
    """
    def __init__(self):
        self.dump_path = "/data/local/tmp/screen_dump.xml"
        self.screenshot_path = "/data/local/tmp/screen.png"

    def _shell(self, cmd):
        try:
            return subprocess.check_output(cmd, shell=True).decode("utf-8")
        except Exception as e:
            print(f"[!] Error de visión: {e}")
            return ""

    def scan_ui(self):
        """Captura y analiza la jerarquía de la interfaz actual (XML)"""
        print("[*] Jarvis escaneando interfaz visual...")
        self._shell(f"uiautomator dump {self.dump_path}")
        
        # Intentamos leer el dump (si estamos en el host, habría que traerlo vía adb)
        # Como Jarvis correrá nativo, lo lee directo del sistema de archivos local
        if os.path.exists(self.dump_path):
            with open(self.dump_path, 'r', encoding='utf-8') as f:
                return f.read()
        return ""

    def find_text_on_screen(self, target_text):
        """Busca las coordenadas de un texto específico en la pantalla"""
        xml_data = self.scan_ui()
        if not xml_data: return None

        try:
            root = ET.fromstring(xml_data)
            for node in root.iter('node'):
                text = node.get('text', '')
                if target_text.lower() in text.lower():
                    bounds = node.get('bounds') # Formato: [x1,y1][x2,y2]
                    print(f"[+] Jarvis localizó '{target_text}' en {bounds}")
                    return self._parse_bounds(bounds)
        except Exception as e:
            print(f"[!] Error analizando XML: {e}")
        
        return None

    def _parse_bounds(self, bounds_str):
        """Convierte '[x1,y1][x2,y2]' en coordenadas (x, y) centrales"""
        import re
        nums = re.findall(r'\d+', bounds_str)
        if len(nums) == 4:
            x1, y1, x2, y2 = map(int, nums)
            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2
            return center_x, center_y
        return None

    def take_screenshot(self):
        """Captura una imagen real de la pantalla"""
        print("[*] Jarvis tomando captura de pantalla...")
        self._shell(f"screencap -p {self.screenshot_path}")
        return self.screenshot_path

if __name__ == "__main__":
    eyes = JarvisEyes()
    # Simulación de búsqueda de un botón 'Aceptar'
    # coords = eyes.find_text_on_screen("Aceptar")
    # if coords: print(f"Botón encontrado en: {coords}")
    print("[*] Módulo de Ojos listo. Jarvis puede leer la pantalla.")