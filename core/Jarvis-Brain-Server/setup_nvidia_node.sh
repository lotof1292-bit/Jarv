#!/bin/bash
# SCRIPT DE INYECCIÓN MAESTRA: NÓDULO NVIDIA (JARVIS-BRAIN)
# Ejecutar este script en la PC con las 2 Tarjetas NVIDIA.

echo "--- INICIANDO DESPLIEGUE DE NÚCLEO JARVIS (MODO NVIDIA) ---"

# 1. Actualización y Dependencias de Sistema
sudo apt-get update && sudo apt-get upgrade -y
sudo apt-get install -y python3-pip git build-essential cmake libopenblas-dev

# 2. Verificación de Drivers NVIDIA
if ! command -v nvidia-smi &> /dev/null
then
    echo "[!] Drivers NVIDIA no detectados. Intentando instalación automática..."
    sudo apt-get install -y nvidia-driver-535 nvidia-utils-535
    echo "[*] Reinicia la PC después de este script para activar los drivers."
fi

# 3. Instalación de Entorno IA (Con soporte CUDA para 2 GPUs)
echo "[*] Instalando motor de IA con soporte CUDA..."
export LLAMA_CUBLAS=1
export CMAKE_ARGS="-DLLAMA_CUBLAS=on"
export FORCE_CMAKE=1
pip install llama-cpp-python[server] fastapi uvicorn requests --upgrade --break-system-packages

# 4. Preparación de Carpeta de Modelos
mkdir -p models
if [ ! -f "models/llama-3-8b.gguf" ]; then
    echo "[*] Descargando Cerebro Llama-3-8B (5GB)..."
    # Usamos un enlace directo o curl para descargar el modelo GGUF optimizado
    # curl -L https://huggingface.co/lmstudio-community/Meta-Llama-3-8B-Instruct-GGUF/resolve/main/Meta-Llama-3-8B-Instruct-Q5_K_M.gguf -o models/llama-3-8b.gguf
fi

# 5. Configuración de Red para Omnipresencia
echo "[*] Configurando firewall para permitir conexiones de Jarvis-Redmi y Jarvis-Dell..."
sudo ufw allow 8000/tcp
sudo ufw enable

echo "--- NÓDULO NVIDIA LISTO PARA ACTIVACIÓN ---"
echo "Usa: 'python3 main_server.py' para encender el cerebro central."
