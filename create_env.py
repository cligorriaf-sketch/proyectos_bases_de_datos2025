# create_env.py
"""
Script para crear automáticamente el archivo .env con la configuración correcta.
"""

def create_env_file():
    """Crea el archivo .env con la configuración correcta."""
    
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
        print("📝 Ahora necesitas editar el archivo .env y agregar:")
        print("   - Tu contraseña de MySQL en DB_PASSWORD=")
        print("   - Tu API key de Groq en GROQ_API_KEY=")
        return True
    except Exception as e:
        print(f"❌ Error al crear archivo .env: {e}")
        return False

if __name__ == "__main__":
    create_env_file()



