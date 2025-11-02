@echo off
REM Acceso directo funcional a la interfaz del agente
title Iniciando Agente de Base de Datos...

echo ============================================
echo   Agente de Base de Datos
echo   Iniciando interfaz de escritorio...
echo ============================================
echo.

REM Cambiar al directorio del script
cd /d "%~dp0"

REM Verificar que Python esté instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    pause
    exit /b 1
)

REM Intenta usar el entorno virtual si existe
if exist ".venv\Scripts\python.exe" (
    echo Usando entorno virtual (.venv)...
    ".\.venv\Scripts\python.exe" ui\desktop.py
) else (
    echo Usando Python del sistema...
    python ui\desktop.py
)

echo.
echo La aplicación ha terminado.
pause

