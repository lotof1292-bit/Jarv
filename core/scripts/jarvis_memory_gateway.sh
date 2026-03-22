#!/bin/bash
# GATEWAY DE MEMORIA - JARVIS
# Sincroniza los recuerdos del Redmi a Google Drive (Jarvismemoria2@gmail.com)

REMOTE_MEMORIA="/data/local/tmp/Jarvis-Body/memorias/"
LOCAL_BACKUP="/home/eli/.gemini/memorias_redmi/"

mkdir -p \$LOCAL_BACKUP

while true; do
    # 1. Extraer recuerdos del Redmi
    adb -s 100.91.61.45:5555 pull \$REMOTE_MEMORIA \$LOCAL_BACKUP > /dev/null 2>&1
    
    # 2. Sincronizar con Google Drive (Próximamente vía rclone o API)
    # Por ahora, mantenemos el backup local seguro
    echo "[!] Recuerdos sincronizados en el Host: \$(date)"
    
    # 3. Dormir hasta el próximo ciclo
    sleep 600 # Cada 10 minutos
done
