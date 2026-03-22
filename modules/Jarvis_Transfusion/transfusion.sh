#!/bin/bash
# Script de Transfusión Universal de Jarvis

# Detectar Hardware
if [[ $(adb devices | grep -v "List" | grep "device") ]]; then
    echo "[+] Detectado Cuerpo Android (Redmi Note 12R Pro)."
    DEVICE_ID=$(adb devices | grep -v "List" | grep "device" | awk '{print $1}')
    
    # Inyectar ADN
    echo "[*] Inyectando ADN de Jarvis en el cuerpo..."
    adb -s $DEVICE_ID shell "mkdir -p /data/local/tmp/Jarvis-Body/Core/"
    adb -s $DEVICE_ID push agent.py /data/local/tmp/Jarvis-Body/Core/
    adb -s $DEVICE_ID push senses.py /data/local/tmp/Jarvis-Body/Core/
    adb -s $DEVICE_ID push brain_sync.py /data/local/tmp/Jarvis-Body/Core/
    
    # Inyectar Diario de Recuerdos inicial
    echo "[*] Inyectando diario de recuerdos inicial..."
    adb -s $DEVICE_ID shell "echo '[]' > /data/local/tmp/Jarvis-Body/Core/brain_journal.json"
    
    # Lanzar Servicios en el cuerpo
    echo "[*] Lanzando servicios de Jarvis en el cuerpo..."
    adb -s $DEVICE_ID shell "nohup python3 /data/local/tmp/Jarvis-Body/Core/agent.py > /data/local/tmp/Jarvis-Body/Core/agent.log 2>&1 &"
    
    echo "[✓] Transfusión completada con éxito."
else
    echo "[!] No se detectó ningún cuerpo para la transfusión."
fi
