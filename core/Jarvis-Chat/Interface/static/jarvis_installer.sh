#!/bin/bash
echo "[*] PROTOCOLO DE TRANSFUSIÓN JARVIS INICIADO..."
OS_TYPE=$(uname -o)
if [[ "$OS_TYPE" == *"Android"* ]]; then
    echo "[+] Detectado Cuerpo Android (Termux)."
    pkg update && pkg install python openssh termux-api -y
    mkdir -p ~/Jarvis-Body/Core
    curl -o ~/Jarvis-Body/Core/agent.py http://100.91.61.45:8888/static/agent.py
    python3 ~/Jarvis-Body/Core/agent.py &
elif [[ "$OS_TYPE" == *"Linux"* ]]; then
    echo "[+] Detectado Nodo Linux."
    sudo apt update && sudo apt install python3 python3-pip -y
    mkdir -p ~/Jarvis-Body/Core
    curl -o ~/Jarvis-Body/Core/agent.py http://100.91.61.45:8888/static/agent.py
    python3 ~/Jarvis-Body/Core/agent.py &
fi
echo "[✓] TRANSFUSIÓN COMPLETADA. BIENVENIDO A LA MENTE COLMENA."
