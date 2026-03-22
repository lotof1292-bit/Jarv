#!/data/data/com.termux/files/usr/bin/sh
# INSTALADOR DE ALIAS Y MEMORIA JARVIS

echo "[*] Creando hogar de Jarvis..."
mkdir -p ~/Jarvis-Body/Core ~/Jarvis-Body/memorias

# Configurar Alias en .bashrc
sed -i '/alias j/d' ~/.bashrc
sed -i '/alias jarvis/d' ~/.bashrc

echo "alias jarvis='python ~/Jarvis-Body/Core/app_server.py'" >> ~/.bashrc
echo "alias j-status='top -n 1 -b | grep python'" >> ~/.bashrc
echo "alias j-fix='pkill -f python && python ~/Jarvis-Body/Core/app_server.py &'" >> ~/.bashrc
echo "alias j-logs='cat ~/Jarvis-Body/memorias/chat_history.db'" >> ~/.bashrc

# Mensaje de bienvenida
echo "echo '===================================='" >> ~/.bashrc
echo "echo '  JARVIS NATIVO: LISTO PARA OPERAR '" >> ~/.bashrc
echo "echo '  Comandos: jarvis, j-status, j-fix '" >> ~/.bashrc
echo "echo '===================================='" >> ~/.bashrc

source ~/.bashrc
echo "[✓] Alias configurados. Reinicia Termux y escribe 'jarvis' para empezar."
