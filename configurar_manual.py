# configurar_manual.py
"""
Script para configurar manualmente las credenciales faltantes.
"""

import os
import sys
import subprocess

def show_current_status():
    """Muestra el estado actual del proyecto."""
    print("🔍 ESTADO ACTUAL DEL PROYECTO")
    print("=" * 50)
    print("✅ Archivos creados y funcionales:")
    print("   - .env (archivo de configuración)")
    print("   - main.py (archivo principal)")
    print("   - agent/groq_sql_agent_working.py (agente SQL)")
    print("   - config/database_config.py (configuración MySQL)")
    print("   - llm/groq_model_config.py (configuración Groq)")
    print("   - test_connection.py (pruebas)")
    print("\n❌ Configuración faltante:")
    print("   - Contraseña de MySQL")
    print("   - API key de Groq")
    print("=" * 50)

def configure_mysql_password():
    """Configura la contraseña de MySQL manualmente."""
    print("\n🔧 CONFIGURACIÓN DE MYSQL")
    print("-" * 30)
    print("Para configurar MySQL necesitas:")
    print("1. Tu contraseña de MySQL (la que usas en MySQL Workbench)")
    print("2. O crear una nueva contraseña")
    print()
    print("💡 Opciones:")
    print("   a) Usar contraseña existente")
    print("   b) Crear nueva contraseña")
    print("   c) Saltar configuración MySQL por ahora")
    print()
    
    choice = input("Selecciona una opción (a/b/c): ").lower().strip()
    
    if choice == 'a':
        password = input("Ingresa tu contraseña de MySQL: ").strip()
        update_env_password(password)
        return password
    elif choice == 'b':
        print("\n📝 Para crear nueva contraseña:")
        print("1. Abre MySQL Workbench")
        print("2. Ve a 'Server' > 'Users and Privileges'")
        print("3. Selecciona 'root'")
        print("4. Cambia la contraseña")
        print("5. Aplica los cambios")
        password = input("\nIngresa la nueva contraseña: ").strip()
        update_env_password(password)
        return password
    elif choice == 'c':
        print("⏭️ Saltando configuración MySQL")
        return None
    else:
        print("❌ Opción inválida")
        return None

def update_env_password(password):
    """Actualiza el archivo .env con la contraseña."""
    try:
        with open('.env', 'r', encoding='utf-8') as f:
            content = f.read()
        
        content = content.replace('DB_PASSWORD=', f'DB_PASSWORD={password}')
        
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(content)
        
        print("✅ Contraseña MySQL configurada en .env")
    except Exception as e:
        print(f"❌ Error al actualizar .env: {e}")

def configure_groq_api():
    """Configura la API key de Groq."""
    print("\n🤖 CONFIGURACIÓN DE GROQ")
    print("-" * 30)
    print("Para obtener tu API key de Groq:")
    print("1. Ve a https://console.groq.com")
    print("2. Regístrate (es gratis)")
    print("3. Ve a 'API Keys'")
    print("4. Crea una nueva API key")
    print("5. Copia la key (empieza con 'gsk_')")
    print()
    
    api_key = input("Ingresa tu API key de Groq: ").strip()
    
    if api_key and api_key.startswith('gsk_'):
        try:
            with open('.env', 'r', encoding='utf-8') as f:
                content = f.read()
            
            content = content.replace('GROQ_API_KEY=', f'GROQ_API_KEY={api_key}')
            
            with open('.env', 'w', encoding='utf-8') as f:
                f.write(content)
            
            print("✅ API key de Groq configurada en .env")
            return True
        except Exception as e:
            print(f"❌ Error al actualizar .env: {e}")
            return False
    else:
        print("❌ API key inválida. Debe empezar con 'gsk_'")
        return False

def test_configuration():
    """Prueba la configuración."""
    print("\n🧪 PROBANDO CONFIGURACIÓN")
    print("-" * 30)
    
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

def show_next_steps():
    """Muestra los próximos pasos."""
    print("\n🎯 PRÓXIMOS PASOS")
    print("=" * 50)
    print("1. Ejecuta las pruebas:")
    print("   python test_connection.py")
    print()
    print("2. Si las pruebas pasan, ejecuta tu agente:")
    print("   python main.py")
    print()
    print("3. Ejemplos de preguntas que puedes hacer:")
    print("   - ¿Cuántos usuarios hay?")
    print("   - Muéstrame los productos más caros")
    print("   - ¿Cuál es el promedio de salarios?")
    print("   - Lista las ventas del último mes")
    print()
    print("4. Comandos especiales en el agente:")
    print("   - 'ayuda' - Ver ejemplos")
    print("   - 'salir' - Terminar programa")
    print("=" * 50)

def main():
    """Función principal."""
    show_current_status()
    
    # Configurar MySQL
    mysql_password = configure_mysql_password()
    
    # Configurar Groq
    groq_configured = configure_groq_api()
    
    if mysql_password and groq_configured:
        print("\n🔄 Probando configuración...")
        if test_configuration():
            print("\n🎉 ¡CONFIGURACIÓN COMPLETADA!")
            print("✅ MySQL configurado")
            print("✅ Groq configurado")
            print("✅ Todas las pruebas pasaron")
            show_next_steps()
        else:
            print("\n⚠️ La configuración tiene problemas")
            print("💡 Revisa los errores anteriores")
    else:
        print("\n📝 CONFIGURACIÓN PARCIAL")
        if mysql_password:
            print("✅ MySQL configurado")
        else:
            print("❌ MySQL no configurado")
        
        if groq_configured:
            print("✅ Groq configurado")
        else:
            print("❌ Groq no configurado")
        
        print("\n💡 Puedes configurar lo que falta manualmente:")
        print("   1. Edita el archivo .env")
        print("   2. Agrega DB_PASSWORD=tu_contraseña")
        print("   3. Agrega GROQ_API_KEY=tu_api_key")
        print("   4. Ejecuta: python test_connection.py")

if __name__ == "__main__":
    main()



