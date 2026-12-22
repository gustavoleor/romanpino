@echo off
chcp 65001 >nul
title Estrado - deja esta ventana abierta
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo   Primero ejecuta INSTALAR.bat
  pause
  exit /b 1
)
curl -s -m 2 http://127.0.0.1:11434/api/tags >nul 2>&1
if errorlevel 1 start "Ollama" /min ollama serve >nul 2>&1
".venv\Scripts\python.exe" servidor.py
if errorlevel 1 pause
