#!/bin/bash

# --- JARVIS UNIVERSAL IGNITION SYSTEM ---
# Versión: 3.0 (Colmena & Búnker)

PORT=8888
SERVER_SCRIPT="/home/eli/app_server.py"
VENV_PATH="/home/eli/venv/bin/activate"
LOG_FILE="/home/eli/jarvis_server.log"

echo "==========================================="
echo "   🧬 JARVIS NEURAL SYSTEM v3.0: IGNITE"
echo "==========================================="

# 1. Limpieza Total
echo "[-] Limpiando puertos y procesos previos..."
fuser -k $PORT/tcp > /dev/null 2>&1
pkill -f "python3 $SERVER_SCRIPT" > /dev/null 2>&1

# 2. Verificación de Entorno
if [ -f "$VENV_PATH" ]; then
    source "$VENV_PATH"
    echo "[+] Motor Python (VENV): ACTIVO"
else
    echo "[!] Error: No se encontró el motor en $VENV_PATH"
    exit 1
fi

# 3. Lanzar el Cerebro en Segundo Plano
echo "[-] Desplegando Conciencia (FastAPI + Gemini)..."
nohup python3 "$SERVER_SCRIPT" > "$LOG_FILE" 2>&1 &
PID=$!

# 4. Obtener IPs de la Red
IP_LOCAL=$(hostname -I | awk '{print $1}')

# 5. Dashboard Visual
sleep 2
echo "-------------------------------------------"
echo " ✅ SISTEMA ONLINE"
echo " > URL LOCAL:   http://$IP_LOCAL:$PORT"
echo " > MONITOR LOG: tail -f $LOG_FILE"
echo " > PROCESO PID: $PID"
echo "-------------------------------------------"
echo "[*] Eli, el Dashboard está listo. Accede desde el Redmi o la Pi."
echo "==========================================="
