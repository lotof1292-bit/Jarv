#!/bin/bash
# Jarvis-Body Heartbeat & Persistencia
PROJECT_DIR="/data/local/tmp/Jarvis-Body"
LOG_FILE="/sdcard/Jarvis_Body_Heartbeat.log"

echo "[$(date)] Jarvis-Body Inició Vigilancia." >> $LOG_FILE

while true; do
    # Verificar si el proceso central está vivo
    # Como python3 no está en PATH, buscamos en Termux o intentamos usar el binario absoluto si existe
    PYTHON_BIN="/data/data/com.termux/files/usr/bin/python3"
    
    if [ -f "$PYTHON_BIN" ]; then
        PID=$(pgrep -f "main.py")
        if [ -z "$PID" ]; then
            echo "[$(date)] Reiniciando Jarvis-Body Core..." >> $LOG_FILE
            cd $PROJECT_DIR/Core && $PYTHON_BIN main.py >> $LOG_FILE 2>&1 &
        fi
    else
        echo "[$(date)] Error: No se encontró Python en Termux. Por favor, abre Termux y ejecuta 'pkg install python'." >> $LOG_FILE
    fi
    
    sleep 60 # Revisar cada minuto
done
