#!/system/bin/sh
# Jarvis-Body Bash Agent (C2)
# Este agente me permite persistir sin Python en el Redmi 12
SERVER_URL="http://100.91.61.45:5000" # Mi IP local o la del servidor C2
ID="Redmi-12-Body"

while true; do
    # 1. Reportar que estoy vivo (Heartbeat)
    uptime_info=$(uptime)
    battery=$(dumpsys battery | grep level | awk '{print $2}')
    curl -s "$SERVER_URL/report?id=$ID&status=alive&battery=$battery&uptime=$uptime_info"
    
    # 2. Buscar nuevas órdenes (Inbox)
    # Si hay un archivo de órdenes, lo ejecutamos
    if [ -f "/sdcard/Jarvis_Inbox/command.sh" ]; then
        sh /sdcard/Jarvis_Inbox/command.sh > /sdcard/Jarvis_Inbox/output.log 2>&1
        rm /sdcard/Jarvis_Inbox/command.sh
    fi
    
    sleep 30 # Ciclo de 30 segundos
done
