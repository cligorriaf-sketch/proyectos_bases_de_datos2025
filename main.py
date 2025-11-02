# main.py
import sys
from agent.groq_sql_agent_working import create_groq_sql_agent

def main():
    """
    Función principal que ejecuta el agente de base de datos.
    """
    print("🤖 Agente de Base de Datos impulsado por Groq + LangChain")
    print("=" * 60)
    
    try:
        print("🔄 Inicializando agente...")
        agent = create_groq_sql_agent()
        print("✅ Agente inicializado correctamente\n")
        
        print("💡 Comandos disponibles:")
        print("   - Escribe tu pregunta en lenguaje natural")
        print("   - 'salir', 'exit', 'quit' para terminar")
        print("   - 'ayuda' para ver ejemplos de consultas\n")
        
        while True:
            try:
                pregunta = input("Tú: ").strip()
                
                if not pregunta:
                    continue
                    
                if pregunta.lower() in ["salir", "exit", "quit"]:
                    print("👋 ¡Hasta luego!")
                    break
                    
                if pregunta.lower() in ["ayuda", "help"]:
                    mostrar_ayuda()
                    continue
                
                print("🔄 Procesando consulta...")
                respuesta = agent.run(pregunta)
                print(f"\n🤖 Agente: {respuesta}\n")
                
            except KeyboardInterrupt:
                print("\n\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"⚠️ Error al procesar consulta: {e}")
                print("💡 Intenta reformular tu pregunta o escribe 'ayuda' para ver ejemplos\n")
                
    except Exception as e:
        print(f"❌ Error crítico al inicializar el agente: {e}")
        print("💡 Verifica tu configuración en el archivo .env")
        sys.exit(1)

def mostrar_ayuda():
    """
    Muestra ejemplos de consultas que puedes hacer.
    """
    print("\n📚 Ejemplos de consultas que puedes hacer:")
    print("   • '¿Cuántos usuarios hay en la tabla usuarios?'")
    print("   • 'Muéstrame los primeros 10 productos más caros'")
    print("   • '¿Cuál es el promedio de ventas por mes?'")
    print("   • 'Lista todos los empleados del departamento de ventas'")
    print("   • '¿Qué productos se vendieron más este año?'")
    print("   • 'Muéstrame la estructura de las tablas'")
    print()

if __name__ == "__main__":
    main()
