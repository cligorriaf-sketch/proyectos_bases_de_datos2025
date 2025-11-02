# fix_all.py
"""
Script maestro para resolver todos los problemas automáticamente.
"""

import os
import sys
import subprocess

def create_env_file():
    """Crea el archivo .env con la configuración correcta."""
    print("🔧 Creando archivo .env...")
    
    env_content = """# Configuración de Base de Datos MySQL
DB_HOST=localhost
DB_PORT=3306
DB_NAME=mi_base_datos
DB_USER=root
DB_PASSWORD=

# Configuración de Groq API
GROQ_API_KEY=

# Configuración del Modelo
GROQ_MODEL=mixtral-8x7b-32768
GROQ_TEMPERATURE=0
GROQ_MAX_TOKENS=1024
"""
    
    try:
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(env_content)
        print("✅ Archivo .env creado correctamente")
        return True
    except Exception as e:
        print(f"❌ Error al crear archivo .env: {e}")
        return False

def install_dependencies():
    """Instala las dependencias necesarias."""
    print("\n📦 Instalando dependencias...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencias instaladas correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al instalar dependencias: {e}")
        return False

def setup_database():
    """Configura la base de datos MySQL."""
    print("\n🗄️ Configurando base de datos MySQL...")
    
    try:
        subprocess.check_call([sys.executable, "setup_mysql.py"])
        print("✅ Base de datos configurada correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al configurar base de datos: {e}")
        return False

def test_configuration():
    """Prueba la configuración completa."""
    print("\n🧪 Probando configuración...")
    
    try:
        subprocess.check_call([sys.executable, "test_connection.py"])
        print("✅ Configuración probada correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error en la prueba de configuración: {e}")
        return False

def main():
    """Función principal que ejecuta todas las correcciones."""
    print("🚀 Iniciando corrección automática de errores...")
    print("=" * 60)
    
    steps = [
        ("Crear archivo .env", create_env_file),
        ("Instalar dependencias", install_dependencies),
        ("Configurar base de datos", setup_database),
        ("Probar configuración", test_configuration)
    ]
    
    completed = 0
    total = len(steps)
    
    for step_name, step_function in steps:
        print(f"\n🔄 {step_name}...")
        if step_function():
            completed += 1
            print(f"✅ {step_name} completado")
        else:
            print(f"❌ Error en {step_name}")
            break
    
    print("\n" + "=" * 60)
    print(f"📊 Progreso: {completed}/{total} pasos completados")
    
    if completed == total:
        print("🎉 ¡Todos los errores han sido corregidos!")
        print("💡 Ahora puedes ejecutar: python main.py")
    else:
        print("⚠️ Algunos errores no pudieron ser corregidos automáticamente")
        print("💡 Revisa los errores anteriores y configura manualmente:")
        print("   1. Edita el archivo .env con tus credenciales")
        print("   2. Obtén tu API key de Groq en console.groq.com")
        print("   3. Ejecuta: python test_connection.py")

if __name__ == "__main__":
    main()



