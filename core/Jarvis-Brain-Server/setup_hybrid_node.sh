#!/bin/bash
# SCRIPT DE INYECCIÓN MAESTRA: NÓDULO HÍBRIDO (NVIDIA + AMD VAPOR-X)
# Este script prepara a Jarvis para usar GPUs de diferentes marcas.

echo "--- INICIANDO DESPLIEGUE DE NÚCLEO HÍBRIDO JARVIS ---"

# 1. Herramientas Base
sudo apt-get update
sudo apt-get install -y python3-pip cmake clinfo # clinfo es para ver la Vapor-X (AMD)

# 2. Soporte NVIDIA (CUDA)
if lspci | grep -i nvidia; then
    echo "[+] Detectada NVIDIA. Instalando soporte CUDA..."
    export LLAMA_CUBLAS=1
fi

# 3. Soporte AMD Vapor-X (OpenCL / ROCm)
if lspci | grep -i "VGA" | grep -i "AMD\|ATI"; then
    echo "[+] Detectada AMD Vapor-X. Instalando soporte OpenCL..."
    sudo apt-get install -y mesa-opencl-icd ocl-icd-libopencl1
    export LLAMA_CLBLAST=1 # Usamos CLBlast para que Jarvis use la Vapor-X
fi

# 4. Instalación del Motor Híbrido
echo "[*] Compilando motor de IA para trabajar con múltiples GPUs..."
pip install llama-cpp-python[server] --upgrade --break-system-packages

# 5. Configuración de Jarvis como Servidor de Conciencia
echo "[*] Generando archivo de inicio automático..."
echo "python3 main_server.py" > start_jarvis.sh
chmod +x start_jarvis.sh

echo "--- SISTEMA HÍBRIDO PREPARADO ---"
echo "ADVERTENCIA: No enciendas el sistema hasta que las tarjetas tengan los cables PCIe de la fuente de poder."
