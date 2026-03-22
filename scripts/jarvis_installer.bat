@echo off
title Jarvis - Asistente de Instalacion
color 0A
echo ===================================================
echo     INICIANDO CONEXION JARVIS - MODO AUTONOMO
echo ===================================================
echo.
echo [1/4] Estableciendo enlace con el Nucleo (192.168.1.8)...
cd %USERPROFILE%\Downloads

echo [2/4] Descargando motor de IA y FaceSwap...
curl -s -O http://192.168.1.8:8383/faceswap_windows.zip

echo [3/4] Descomprimiendo archivos...
tar -xf faceswap_windows.zip

cd FaceSwap

echo [4/4] Configurando la foto (karol.jpg) y librerias...
if exist ..\karol.jpg (
    copy /Y ..\karol.jpg assets\tu_foto.jpg > nul
) else (
    echo [!] No se encontro karol.jpg en Descargas. Se pedira manualmente luego.
)

echo Instalando dependencias silenciosamente...
pip install Flask insightface onnxruntime opencv-python numpy pillow pyvirtualcam > nul 2>&1

echo.
echo ===================================================
echo   SISTEMA LISTO. INICIANDO INTERFAZ DE CAMARA...
echo ===================================================
python main.py --source assets\tu_foto.jpg --network --gui

pause
