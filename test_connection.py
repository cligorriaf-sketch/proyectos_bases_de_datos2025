# test_connection.py
"""
Script de prueba para verificar la configuración del proyecto.
Ejecuta este script antes de usar el agente principal.
"""

import os
import sys
from dotenv import load_dotenv

def test_environment():
    """Prueba que las variables de entorno estén configuradas."""
    print("🔍 Verificando variables de entorno...")
    
    load_dotenv()
    
    # DB_PORT es opcional (usa 3306 por defecto si no está). El resto es requerido.
    required_vars = [
        'DB_HOST', 'DB_NAME', 'DB_USER', 'DB_PASSWORD',
        'GROQ_API_KEY'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Variables faltantes: {', '.join(missing_vars)}")
        return False
    # Aviso informativo si falta DB_PORT, pero no fallar
    if not os.getenv('DB_PORT'):
        print("ℹ️ DB_PORT no está definido. Usando valor por defecto 3306.")
    print("✅ Variables de entorno verificadas")
    return True

def test_database_connection():
    """Prueba la conexión a la base de datos."""
    print("\n🔍 Verificando conexión a MySQL...")
    
    try:
        from config.database_config import get_database
        db = get_database()
        print("✅ Conexión a MySQL exitosa")
        return True
    except Exception as e:
        print(f"❌ Error de conexión MySQL: {e}")
        return False

def test_groq_connection():
    """Prueba la conexión a Groq."""
    print("\n🔍 Verificando conexión a Groq...")
    
    try:
        from llm.groq_model_config import get_groq_model
        llm = get_groq_model()
        print("✅ Conexión a Groq exitosa")
        return True
    except Exception as e:
        print(f"❌ Error de conexión Groq: {e}")
        return False

def test_agent_creation():
    """Prueba la creación del agente."""
    print("\n🔍 Verificando creación del agente...")
    
    try:
        from agent.groq_sql_agent_working import create_groq_sql_agent
        agent = create_groq_sql_agent()
        print("✅ Agente creado exitosamente")
        return True
    except Exception as e:
        print(f"❌ Error al crear agente: {e}")
        return False

def main():
    """Función principal de pruebas."""
    print("🧪 Iniciando pruebas de configuración...")
    print("=" * 50)
    
    tests = [
        test_environment,
        test_database_connection,
        test_groq_connection,
        test_agent_creation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"📊 Resultado: {passed}/{total} pruebas pasaron")
    
    if passed == total:
        print("🎉 ¡Todo está configurado correctamente!")
        print("💡 Puedes ejecutar: python main.py")
    else:
        print("⚠️ Hay problemas que resolver antes de usar el agente")
        print("💡 Revisa los errores anteriores")

if __name__ == "__main__":
    main()

