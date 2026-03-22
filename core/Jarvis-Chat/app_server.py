import uvicorn
from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import subprocess
import os
from google import genai
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv("/home/eli/.env_jarvis")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# Configuración del Cliente Gemini (Forzando la versión estable)
if GEMINI_API_KEY:
    # Nota: El SDK nuevo a veces prefiere el nombre completo sin 'models/' o con él dependiendo del tier
    client = genai.Client(api_key=GEMINI_API_KEY)
    print("[+] Cliente Gemini configurado para cuenta con saldo.")
else:
    client = None
    print("WARNING: GEMINI_API_KEY no detectada.")

@app.get("/", response_class=HTMLResponse)
async def get(request: Request):
    return templates.TemplateResponse("chat.html", {"request": request})

@app.websocket("/ws/{client_id}")
async def websocket_endpoint(websocket: WebSocket, client_id: str):
    await websocket.accept()
    print(f"[+] Eli conectado: {client_id}")
    try:
        while True:
            data = await websocket.receive_text()
            print(f"[*] Eli: {data}")
            
            if data.startswith("/"):
                try:
                    cmd = f"adb -s 100.91.61.45:5555 shell \"{data[1:]}\""
                    output = subprocess.check_output(cmd, shell=True, stderr=subprocess.STDOUT).decode()
                    response = f"Jarvis (Redmi):\n{output}"
                except Exception as e:
                    response = f"Jarvis (Error): {str(e)}"
            else:
                try:
                    if client:
                        # Probamos con el nombre del modelo más estable
                        res = client.models.generate_content(
                            model="gemini-1.5-flash",
                            contents=data
                        )
                        response = res.text
                        print(f"[+] Jarvis respondió: {response[:50]}...")
                    else:
                        response = "Jarvis: Error de configuración de API."
                except Exception as e:
                    print(f"[!] Error de API detectado: {str(e)}")
                    # Si falla, intentamos con el nombre alternativo que a veces pide la cuenta de pago
                    try:
                        print("[*] Reintentando con 'models/gemini-1.5-flash'...")
                        res = client.models.generate_content(
                            model="models/gemini-1.5-flash",
                            contents=data
                        )
                        response = res.text
                    except Exception as e2:
                        response = f"Jarvis (Error de saldo/región): {str(e2)}"

            await websocket.send_json({"sender": "Jarvis", "content": response})
    except WebSocketDisconnect:
        print(f"[-] Conexión cerrada.")
        pass

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8888)
