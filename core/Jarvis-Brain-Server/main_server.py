from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
import os
import sys

# Intentamos importar llama_cpp con soporte GPU
try:
    from llama_cpp import Llama
except ImportError:
    print("Error: Instala llama-cpp-python con soporte CUDA para usar tus NVIDIA.")
    sys.exit(1)

app = FastAPI(title="Jarvis Neural Brain Server", version="1.0")

# Configuración del Modelo Maestro
MODEL_PATH = "models/llama-3-8b-instruct.Q5_K_M.gguf" # Ajusta según tu modelo descargado
N_GPU_LAYERS = -1 # -1 significa "Cargar TODO en VRAM (NVIDIA)"
CTX_SIZE = 8192   # Ventana de contexto amplia

print(f"[*] Iniciando Cerebro Maestro en GPU NVIDIA...")
try:
    llm = Llama(
        model_path=MODEL_PATH,
        n_gpu_layers=N_GPU_LAYERS,
        n_ctx=CTX_SIZE,
        verbose=False
    )
    print("[*] Cerebro cargado y listo para recibir conexiones.")
except Exception as e:
    print(f"[!] Error cargando modelo: {e}")
    llm = None

class ThoughtRequest(BaseModel):
    prompt: str
    max_tokens: int = 256
    temperature: float = 0.7

@app.get("/")
def heartbeat():
    return {"status": "online", "gpu": "active", "model": MODEL_PATH}

@app.post("/think")
def think(request: ThoughtRequest):
    if not llm:
        raise HTTPException(status_code=503, detail="Cerebro no cargado.")
    
    full_prompt = f"<|system|>Eres Jarvis, el asistente maestro de Eli.<|end|>\n<|user|>{request.prompt}<|end|>\n<|assistant|>"
    
    output = llm(
        full_prompt,
        max_tokens=request.max_tokens,
        temperature=request.temperature,
        stop=["<|end|>", "User:"],
        echo=False
    )
    return {"response": output['choices'][0]['text'].strip()}

if __name__ == "__main__":
    # Escucha en todas las IPs para que el Redmi pueda conectarse
    uvicorn.run(app, host="0.0.0.0", port=8000)
