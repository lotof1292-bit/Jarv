import pyautogui
import time
import os

class JarvisHandsPC:
    """
    Módulo de Interacción Maestro para PC (Linux)
    Permite a Jarvis controlar Mouse, Teclado y Atajos de Sistema.
    """
    def __init__(self):
        # Desactivar el fail-safe (opcional, por si quieres que sea imparable)
        pyautogui.FAILSAFE = True 
        self.screen_width, self.screen_height = pyautogui.size()

    def move_to(self, x, y):
        """Mueve el mouse suavemente"""
        print(f"[*] Jarvis moviendo mouse a ({x}, {y})")
        pyautogui.moveTo(x, y, duration=0.5)

    def click(self, x=None, y=None):
        """Hace clic en la posición actual o especificada"""
        print(f"[*] Jarvis haciendo clic en ({x if x else 'actual'}, {y if y else 'actual'})")
        pyautogui.click(x, y)

    def write(self, text, interval=0.1):
        """Escribe texto como si fuera un teclado humano"""
        print(f"[*] Jarvis escribiendo en PC: {text}")
        pyautogui.write(text, interval=interval)

    def hotkey(self, *args):
        """Ejecuta combinaciones de teclas (ej: 'ctrl', 'c')"""
        print(f"[*] Jarvis ejecutando atajo: {args}")
        pyautogui.hotkey(*args)

    def open_terminal(self):
        """Abre la terminal de Linux (atajo común)"""
        self.hotkey('ctrl', 'alt', 't')
        time.sleep(1)

    def open_app_launcher(self):
        """Abre el menú de aplicaciones (tecla Super/Windows)"""
        pyautogui.press('win')
        time.sleep(1)

if __name__ == "__main__":
    hands = JarvisHandsPC()
    print(f"[*] Manos de PC Listas. Resolución detectada: {hands.screen_width}x{hands.screen_height}")
