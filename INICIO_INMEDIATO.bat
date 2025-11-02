@echo off
REM Acceso directo funcional a la interfaz del agente
REM Actualizado: 2024

title Iniciando Agente de Base de Datos...
color 0A

echo ========================================
echo    AGENTE DE BASE DE DATOS IA
echo ========================================
echo.
echo Verificando configuración...

REM Cambiar al directorio del script
cd /d "%~dp0"

REM Verificar que Python esté instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en el PATH
    echo.
    pause
    exit /b 1
)

REM Intentar usar entorno virtual si existe
if exist ".venv\Scripts\python.exe" (
    echo Usando entorno virtual...
    call ".venv\Scripts\python.exe" ui\desktop.py
) else (
    echo Usando Python del sistema...
    python ui\desktop.py
)

if errorlevel 1 (
    echo.
    echo ERROR: No se pudo iniciar la aplicación
    echo.
    pause
)

exit

