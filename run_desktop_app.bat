@echo off
REM Inicia la interfaz de escritorio del agente de base de datos.
REM Asegúrate de que las dependencias estén instaladas (pip install -r requirements.txt).

REM Intenta usar el entorno virtual si existe
IF EXIST ".venv\Scripts\python.exe" (
    echo Usando entorno virtual...
    ".\.venv\Scripts\python.exe" ui/desktop.py
) ELSE (
    echo No se encontró entorno virtual. Usando Python del sistema...
    python ui/desktop.py
)

echo.
echo La aplicación de escritorio se ha cerrado.
pause








