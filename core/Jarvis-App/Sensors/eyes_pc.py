import pyautogui
import pytesseract
from PIL import Image
import os
import time

class JarvisEyesPC:
    """
    Módulo de Visión Maestro para PC (Linux)
    Captura la pantalla y usa OCR para que Jarvis pueda leer lo que ves.
    """
    def __init__(self):
        # Asegúrate de que tesseract esté en el PATH
        self.screenshot_path = "/tmp/jarvis_eye_pc.png"

    def take_snapshot(self):
        """Captura toda la pantalla actual"""
        screenshot = pyautogui.screenshot()
        screenshot.save(self.screenshot_path)
        return screenshot

    def read_screen_text(self):
        """Lee todo el texto visible en el monitor"""
        print("[*] Jarvis escaneando tu monitor...")
        screenshot = self.take_snapshot()
        text = pytesseract.image_to_string(screenshot)
        return text

    def find_text_on_screen(self, target_text):
        """
        Busca la posición de un texto específico.
        Ideal para 'Hacer clic en el botón de Aceptar' que no tiene coordenadas fijas.
        """
        data = pytesseract.image_to_data(self.take_snapshot(), output_type=pytesseract.Output.DICT)
        for i, text in enumerate(data['text']):
            if target_text.lower() in text.lower():
                x, y, w, h = data['left'][i], data['top'][i], data['width'][i], data['height'][i]
                center_x = x + w // 2
                center_y = y + h // 2
                print(f"[+] Jarvis localizó '{target_text}' en pantalla: ({center_x}, {center_y})")
                return center_x, center_y
        return None

if __name__ == "__main__":
    eyes = JarvisEyesPC()
    # print("[*] Texto detectado en pantalla:\n", eyes.read_screen_text())
    print("[*] Ojos de PC listos. Jarvis puede leer tu monitor.")
