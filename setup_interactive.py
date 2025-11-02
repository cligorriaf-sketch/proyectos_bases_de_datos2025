# setup_interactive.py
"""
Script interactivo para configurar el proyecto paso a paso.
"""

import os
import sys
import subprocess

def get_user_input(prompt, default=""):
    """Obtiene entrada del usuario con valor por defecto."""
    user_input = input(f"{prompt} [{default}]: ").strip()
    return user_input if user_input else default

def create_env_interactive():
    """Crea el archivo .env de forma interactiva."""
    print("🔧 Configurando archivo .env...")
    print("=" * 40)
    
    # Obtener configuración de MySQL
    print("\n📊 Configuración de MySQL:")
    db_host = get_user_input("Host de MySQL", "localhost")
    db_port = get_user_input("Puerto de MySQL", "3306")
    db_name = get_user_input("Nombre de la base de datos", "mi_base_datos")
    db_user = get_user_input("Usuario de MySQL", "root")
    db_password = get_user_input("Contraseña de MySQL", "")
    
    # Obtener configuración de Groq
    print("\n🤖 Configuración de Groq:")
    groq_api_key = get_user_input("API Key de Groq (obtén en console.groq.com)", "")
    
    if not groq_api_key:
        print("⚠️ Necesitas obtener una API key de Groq:")
        print("   1. Ve a https://console.groq.com")
        print("   2. Regístrate (es gratis)")
        print("   3. Ve a 'API Keys'")
        print("   4. Crea una nueva API key")
        print("   5. Copia la key (empieza con 'gsk_')")
        groq_api_key = get_user_input("API Key de Groq", "")
    
    # Crear contenido del archivo .env
    env_content = f"""# Configuración de Base de Datos MySQL
DB_HOST={db_host}
DB_PORT={db_port}
DB_NAME={db_name}
DB_USER={db_user}
DB_PASSWORD={db_password}

# Configuración de Groq API
GROQ_API_KEY={groq_api_key}

# Configuración del Modelo
GROQ_MODEL=mixtral-8x7b-32768
GROQ_TEMPERATURE=0
GROQ_MAX_TOKENS=1024
"""
    
    # Escribir archivo
    try:
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        print("✅ Archivo .env creado correctamente")
        return True
    except Exception as e:
        print(f"❌ Error al crear archivo .env: {e}")
        return False

def install_dependencies():
    """Instala las dependencias."""
    print("\n📦 Instalando dependencias...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencias instaladas correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al instalar dependencias: {e}")
        return False

def setup_database():
    """Configura la base de datos."""
    print("\n🗄️ Configurando base de datos...")
    
    try:
        subprocess.check_call([sys.executable, "setup_mysql.py"])
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al configurar base de datos: {e}")
        return False

def test_configuration():
    """Prueba la configuración."""
    print("\n🧪 Probando configuración...")
    
    try:
        result = subprocess.run([sys.executable, "test_connection.py"], 
                              capture_output=True, text=True)
        print(result.stdout)
        if result.stderr:
            print("Errores:", result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error al probar configuración: {e}")
        return False

def main():
    """Función principal."""
    print("🚀 Configuración Interactiva del Proyecto")
    print("=" * 50)
    print("Este script te guiará paso a paso para configurar tu proyecto.")
    print()
    
    # Paso 1: Crear .env
    if not create_env_interactive():
        print("❌ Error al crear archivo .env")
        return
    
    # Paso 2: Instalar dependencias
    if not install_dependencies():
        print("❌ Error al instalar dependencias")
        return
    
    # Paso 3: Configurar base de datos
    if not setup_database():
        print("❌ Error al configurar base de datos")
        return
    
    # Paso 4: Probar configuración
    if test_configuration():
        print("\n🎉 ¡Configuración completada exitosamente!")
        print("💡 Ahora puedes ejecutar: python main.py")
    else:
        print("\n⚠️ La configuración tiene algunos problemas")
        print("💡 Revisa los errores anteriores")

if __name__ == "__main__":
    main()



