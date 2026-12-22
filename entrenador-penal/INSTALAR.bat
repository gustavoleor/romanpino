@echo off
chcp 65001 >nul
title Estrado - Instalacion
cd /d "%~dp0"
echo.
echo   ESTRADO - Instalacion (se hace una sola vez)
echo   Puede tardar entre 10 y 30 minutos, segun tu internet.
echo.

set "PY="
for %%V in (3.11 3.13 3.12) do py -%%V --version >nul 2>&1 && set "PY=py -%%V"
if not defined PY python -c "import sys; sys.exit(not (3,10) <= sys.version_info[:2] <= (3,13))" >nul 2>&1 && set "PY=python"
if not defined PY (
  echo   Falta Python. Lo instalo ahora. Si Windows pide permiso, acepta.
  winget install -e --id Python.Python.3.12 --scope user --accept-package-agreements --accept-source-agreements
  echo.
  echo   Python quedo instalado. Cerra esta ventana y volve a abrir INSTALAR.bat.
  pause
  exit /b 0
)

echo   [1 de 4] Preparando la app...
if not exist ".venv\Scripts\python.exe" %PY% -m venv .venv
if not exist ".venv\Scripts\python.exe" goto falla

echo   [2 de 4] Instalando el reconocimiento de voz y el lector de PDF...
".venv\Scripts\python.exe" -m pip install --upgrade pip --quiet
".venv\Scripts\python.exe" -m pip install -r requisitos.txt
if errorlevel 1 goto falla

echo   [3 de 4] Descargando el modelo de voz (unos 2 GB)...
".venv\Scripts\python.exe" -c "from faster_whisper import WhisperModel; [WhisperModel(m, device='cpu', compute_type='int8') for m in ('small', 'large-v3-turbo')]; print('  Listo.')"
if errorlevel 1 echo   No se pudo descargar ahora. La app lo va a intentar de nuevo al abrirse.

echo   [4 de 4] Descargando la inteligencia artificial (3,3 GB)...
ollama --version >nul 2>&1
if errorlevel 1 (
  echo   No encuentro Ollama. Instalalo desde https://ollama.com/download y volve a ejecutar este archivo.
) else (
  ollama pull qwen3.5:4b
  if errorlevel 1 echo   No se pudo descargar el modelo. Abri Ollama, actualizalo si hace falta y volve a ejecutar este archivo.
)

echo.
echo   Terminado. Para usar la app, hace doble clic en INICIAR.bat
echo.
pause
exit /b 0

:falla
echo.
echo   Algo fallo. Sacale una foto a esta ventana: el mensaje de arriba dice que paso.
pause
exit /b 1
