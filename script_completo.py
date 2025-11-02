# script_completo.py
"""
Script completo para configurar y ejecutar el agente de base de datos.
Este script hace todo automáticamente: configuración, corrección de errores y ejecución.
"""

import os
import sys
import subprocess
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv
import re

def print_header():
    """Imprime el encabezado del script."""
    print("🚀 SCRIPT COMPLETO - AGENTE DE BASE DE DATOS")
    print("=" * 60)
    print("Este script configura automáticamente todo tu proyecto:")
    print("✅ Crea archivo .env")
    print("✅ Instala dependencias")
    print("✅ Configura MySQL")
    print("✅ Corrige errores")
    print("✅ Ejecuta el agente")
    print("=" * 60)

def create_env_file():
    """Crea el archivo .env con configuración completa."""
    print("\n🔧 Paso 1: Creando archivo .env...")
    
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
    """Instala todas las dependencias necesarias."""
    print("\n📦 Paso 2: Instalando dependencias...")
    
    dependencies = [
        "langchain>=0.1.0",
        "langchain-community>=0.0.10", 
        "langchain-groq>=0.0.1",
        "mysql-connector-python>=8.2.0",
        "python-dotenv>=1.0.0",
        "sqlalchemy>=2.0.23",
        "pymysql>=1.0.0"
    ]
    
    try:
        for dep in dependencies:
            print(f"   Instalando {dep}...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", dep], 
                                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("✅ Todas las dependencias instaladas correctamente")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al instalar dependencias: {e}")
        return False

def setup_database():
    """Configura la base de datos MySQL automáticamente."""
    print("\n🗄️ Paso 3: Configurando base de datos MySQL...")
    
    try:
        # Cargar variables de entorno
        load_dotenv()
        
        db_host = os.getenv("DB_HOST", "localhost")
        db_port = int(os.getenv("DB_PORT", "3306"))
        db_name = os.getenv("DB_NAME", "mi_base_datos")
        db_user = os.getenv("DB_USER", "root")
        db_password = os.getenv("DB_PASSWORD", "")
        
        print(f"   Conectando a MySQL en {db_host}:{db_port}")
        
        # Conectar sin especificar base de datos
        connection = mysql.connector.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_password
        )
        
        if connection.is_connected():
            print("   ✅ Conexión a MySQL exitosa")
            cursor = connection.cursor()
            
            # Crear base de datos
            print(f"   📊 Creando base de datos '{db_name}'...")
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
            cursor.execute(f"USE {db_name}")
            print(f"   ✅ Base de datos '{db_name}' creada/verificada")
            
            # Crear tablas
            print("   👥 Creando tabla usuarios...")
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nombre VARCHAR(100) NOT NULL,
                    email VARCHAR(150) UNIQUE NOT NULL,
                    edad INT,
                    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    activo BOOLEAN DEFAULT TRUE
                )
            """)
            
            print("   🛍️ Creando tabla productos...")
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS productos (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nombre VARCHAR(200) NOT NULL,
                    precio DECIMAL(10,2) NOT NULL,
                    categoria VARCHAR(100),
                    stock INT DEFAULT 0,
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            print("   👷 Creando tabla empleados...")
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS empleados (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nombre VARCHAR(100) NOT NULL,
                    apellido VARCHAR(100) NOT NULL,
                    departamento VARCHAR(100),
                    salario DECIMAL(10,2),
                    fecha_contratacion DATE
                )
            """)
            
            print("   💰 Creando tabla ventas...")
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS ventas (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    usuario_id INT,
                    producto_id INT,
                    cantidad INT NOT NULL,
                    precio_total DECIMAL(10,2) NOT NULL,
                    fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
                    FOREIGN KEY (producto_id) REFERENCES productos(id)
                )
            """)
            
            # Insertar datos de ejemplo
            print("   📝 Insertando datos de ejemplo...")
            
            # Limpiar datos existentes
            cursor.execute("DELETE FROM ventas")
            cursor.execute("DELETE FROM usuarios")
            cursor.execute("DELETE FROM productos")
            cursor.execute("DELETE FROM empleados")
            
            # Usuarios
            usuarios_data = [
                ('Juan Pérez', 'juan.perez@email.com', 28),
                ('María García', 'maria.garcia@email.com', 34),
                ('Carlos López', 'carlos.lopez@email.com', 25),
                ('Ana Martínez', 'ana.martinez@email.com', 31),
                ('Luis Rodríguez', 'luis.rodriguez@email.com', 29)
            ]
            cursor.executemany("""
                INSERT INTO usuarios (nombre, email, edad) VALUES (%s, %s, %s)
            """, usuarios_data)
            
            # Productos
            productos_data = [
                ('Laptop Dell XPS', 1299.99, 'Electrónicos', 15),
                ('iPhone 15', 999.99, 'Electrónicos', 25),
                ('Samsung Galaxy S24', 899.99, 'Electrónicos', 20),
                ('MacBook Pro', 1999.99, 'Electrónicos', 8),
                ('iPad Air', 599.99, 'Electrónicos', 12),
                ('AirPods Pro', 249.99, 'Accesorios', 30),
                ('Apple Watch', 399.99, 'Accesorios', 18),
                ('Teclado Mecánico', 89.99, 'Accesorios', 45)
            ]
            cursor.executemany("""
                INSERT INTO productos (nombre, precio, categoria, stock) VALUES (%s, %s, %s, %s)
            """, productos_data)
            
            # Empleados
            empleados_data = [
                ('Roberto', 'Silva', 'Ventas', 3500.00, '2023-01-15'),
                ('Elena', 'Vargas', 'Marketing', 3200.00, '2023-03-20'),
                ('Miguel', 'Torres', 'IT', 4500.00, '2022-11-10'),
                ('Sofia', 'Mendoza', 'Ventas', 3800.00, '2023-06-05'),
                ('Diego', 'Herrera', 'Recursos Humanos', 3000.00, '2023-02-28')
            ]
            cursor.executemany("""
                INSERT INTO empleados (nombre, apellido, departamento, salario, fecha_contratacion) VALUES (%s, %s, %s, %s, %s)
            """, empleados_data)
            
            # Ventas
            ventas_data = [
                (1, 1, 1, 1299.99),
                (2, 2, 1, 999.99),
                (3, 3, 1, 899.99),
                (1, 6, 2, 499.98),
                (4, 4, 1, 1999.99),
                (5, 5, 1, 599.99),
                (2, 7, 1, 399.99),
                (3, 8, 1, 89.99)
            ]
            cursor.executemany("""
                INSERT INTO ventas (usuario_id, producto_id, cantidad, precio_total) VALUES (%s, %s, %s, %s)
            """, ventas_data)
            
            connection.commit()
            print("   ✅ Datos insertados correctamente")
            
            # Verificar datos
            cursor.execute("SELECT COUNT(*) FROM usuarios")
            usuarios_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM productos")
            productos_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM empleados")
            empleados_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM ventas")
            ventas_count = cursor.fetchone()[0]
            
            print(f"\n   📊 Resumen de datos:")
            print(f"      👥 Usuarios: {usuarios_count}")
            print(f"      🛍️ Productos: {productos_count}")
            print(f"      👷 Empleados: {empleados_count}")
            print(f"      💰 Ventas: {ventas_count}")
            
            print("   ✅ Base de datos configurada correctamente")
            return True
            
    except Error as e:
        print(f"   ❌ Error de MySQL: {e}")
        if "Access denied" in str(e):
            print("   💡 Verifica tu usuario y contraseña en el archivo .env")
        elif "Can't connect" in str(e):
            print("   💡 Verifica que MySQL esté ejecutándose")
        return False
        
    except Exception as e:
        print(f"   ❌ Error inesperado: {e}")
        return False
        
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()

def create_working_agent():
    """Crea el archivo del agente que funciona."""
    print("\n🤖 Paso 4: Creando agente SQL funcional...")
    
    agent_content = '''# agent/groq_sql_agent_working.py
"""
Versión del agente SQL que funciona con todas las versiones de LangChain.
"""

from langchain_community.agent_toolkits import create_sql_agent
from langchain.agents import AgentType
from langchain_community.utilities import SQLDatabase
from llm.groq_model_config import get_groq_model
from config.database_config import get_database

def create_groq_sql_agent():
    """
    Crea un agente LangChain con LLM Groq y conexión SQL.
    """
    try:
        print("🔄 Configurando agente SQL...")
        
        # Obtener modelo LLM
        llm = get_groq_model()
        
        # Obtener conexión a base de datos
        db = get_database()
        
        # Crear toolkit SQL
        from langchain_community.agent_toolkits import SQLDatabaseToolkit
        toolkit = SQLDatabaseToolkit(db=db, llm=llm)
        
        # Crear agente SQL con toolkit
        agent = create_sql_agent(
            llm=llm,
            toolkit=toolkit,
            agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=3,
            early_stopping_method="generate"
        )
        
        print("✅ Agente SQL configurado correctamente")
        return agent
        
    except Exception as e:
        print(f"❌ Error al crear el agente SQL: {e}")
        print("💡 Verifica que:")
        print("   - Las credenciales de MySQL sean correctas")
        print("   - La API key de Groq sea válida")
        print("   - La base de datos exista y tenga tablas")
        raise
'''
    
    try:
        # Crear directorio agent si no existe
        os.makedirs('agent', exist_ok=True)
        
        with open('agent/groq_sql_agent_working.py', 'w', encoding='utf-8') as f:
            f.write(agent_content)
        print("✅ Agente SQL funcional creado")
        return True
    except Exception as e:
        print(f"❌ Error al crear agente: {e}")
        return False

def create_config_files():
    """Crea los archivos de configuración necesarios."""
    print("\n⚙️ Paso 5: Creando archivos de configuración...")
    
    # Crear directorios
    os.makedirs('config', exist_ok=True)
    os.makedirs('llm', exist_ok=True)
    
    # database_config.py
    db_config = '''# config/database_config.py
import os
from langchain_community.utilities import SQLDatabase
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

def format_database_error(error: Exception) -> str:
    """
    Formatea errores de base de datos con mensajes más claros.
    """
    error_msg = str(error).lower()
    
    if "access denied" in error_msg:
        return """
❌ Error de acceso a la base de datos:
   • Verifica tu usuario y contraseña en el archivo .env
   • Asegúrate de que el usuario tenga permisos en la base de datos
   • Revisa que la base de datos exista
        """
    
    elif "can't connect" in error_msg or "connection refused" in error_msg:
        return """
❌ Error de conexión a MySQL:
   • Verifica que MySQL esté ejecutándose
   • Revisa el host y puerto en el archivo .env
   • Confirma que MySQL esté escuchando en el puerto 3306
        """
    
    elif "unknown database" in error_msg:
        return """
❌ Base de datos no encontrada:
   • La base de datos especificada no existe
   • Ejecuta el script setup_database.sql en MySQL Workbench
   • Verifica el nombre de la base de datos en .env
        """
    
    elif "table" in error_msg and "doesn't exist" in error_msg:
        return """
❌ Tabla no encontrada:
   • La tabla especificada no existe en la base de datos
   • Ejecuta el script setup_database.sql para crear las tablas
   • Verifica que hayas ejecutado el script correctamente
        """
    
    else:
        return f"❌ Error de base de datos: {error}"

def get_database():
    """
    Devuelve un objeto de conexión a la base de datos MySQL.
    """
    try:
        # Obtener configuración desde variables de entorno
        db_host = os.getenv("DB_HOST", "localhost")
        db_port = os.getenv("DB_PORT", "3306")
        db_name = os.getenv("DB_NAME", "mi_base_datos")
        db_user = os.getenv("DB_USER", "root")
        db_password = os.getenv("DB_PASSWORD", "")
        
        # Construir URI de conexión MySQL
        db_uri = f"mysql+mysqlconnector://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
        
        print(f"🔗 Conectando a MySQL: {db_host}:{db_port}/{db_name}")
        db = SQLDatabase.from_uri(db_uri)
        
        # Verificar conexión
        db.get_table_info()
        print("✅ Conexión a MySQL establecida correctamente")
        
        return db
        
    except Exception as e:
        print(format_database_error(e))
        raise
'''
    
    # groq_model_config.py
    groq_config = '''# llm/groq_model_config.py
import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

def format_groq_error(error: Exception) -> str:
    """
    Formatea errores de Groq con mensajes más claros.
    """
    error_msg = str(error).lower()
    
    if "api key" in error_msg or "unauthorized" in error_msg:
        return """
❌ Error de API Key de Groq:
   • Verifica que GROQ_API_KEY esté configurada en .env
   • Confirma que la API key sea válida
   • Obtén una nueva API key en console.groq.com
        """
    
    elif "rate limit" in error_msg:
        return """
❌ Límite de velocidad excedido:
   • Has excedido el límite de requests por minuto
   • Espera unos minutos antes de intentar nuevamente
   • Considera usar un modelo diferente
        """
    
    elif "model" in error_msg and "not found" in error_msg:
        return """
❌ Modelo no encontrado:
   • El modelo especificado no está disponible
   • Verifica GROQ_MODEL en .env
   • Modelos disponibles: mixtral-8x7b-32768, llama3-70b-8192
        """
    
    elif "network" in error_msg or "connection" in error_msg:
        return """
❌ Error de conexión a Groq:
   • Verifica tu conexión a internet
   • Groq puede estar experimentando problemas
   • Intenta nuevamente en unos minutos
        """
    
    else:
        return f"❌ Error de Groq: {error}"

def get_groq_model():
    """
    Crea un modelo LLM de Groq compatible con LangChain.
    """
    try:
        # Obtener configuración desde variables de entorno
        api_key = os.getenv("GROQ_API_KEY")
        model = os.getenv("GROQ_MODEL", "mixtral-8x7b-32768")
        temperature = float(os.getenv("GROQ_TEMPERATURE", "0"))
        max_tokens = int(os.getenv("GROQ_MAX_TOKENS", "1024"))
        
        if not api_key:
            raise ValueError("GROQ_API_KEY no está configurada en el archivo .env")
        
        print(f"🤖 Inicializando modelo Groq: {model}")
        
        llm = ChatGroq(
            groq_api_key=api_key,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens
        )
        
        print("✅ Modelo Groq configurado correctamente")
        return llm
        
    except Exception as e:
        print(format_groq_error(e))
        raise
'''
    
    try:
        with open('config/database_config.py', 'w', encoding='utf-8') as f:
            f.write(db_config)
        
        with open('llm/groq_model_config.py', 'w', encoding='utf-8') as f:
            f.write(groq_config)
        
        print("✅ Archivos de configuración creados")
        return True
    except Exception as e:
        print(f"❌ Error al crear archivos de configuración: {e}")
        return False

def create_main_file():
    """Crea el archivo main.py principal."""
    print("\n📄 Paso 6: Creando archivo principal...")
    
    main_content = '''# main.py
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
        print("✅ Agente inicializado correctamente\\n")
        
        print("💡 Comandos disponibles:")
        print("   - Escribe tu pregunta en lenguaje natural")
        print("   - 'salir', 'exit', 'quit' para terminar")
        print("   - 'ayuda' para ver ejemplos de consultas\\n")
        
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
                print(f"\\n🤖 Agente: {respuesta}\\n")
                
            except KeyboardInterrupt:
                print("\\n\\n👋 ¡Hasta luego!")
                break
            except Exception as e:
                print(f"⚠️ Error al procesar consulta: {e}")
                print("💡 Intenta reformular tu pregunta o escribe 'ayuda' para ver ejemplos\\n")
                
    except Exception as e:
        print(f"❌ Error crítico al inicializar el agente: {e}")
        print("💡 Verifica tu configuración en el archivo .env")
        sys.exit(1)

def mostrar_ayuda():
    """
    Muestra ejemplos de consultas que puedes hacer.
    """
    print("\\n📚 Ejemplos de consultas que puedes hacer:")
    print("   • '¿Cuántos usuarios hay en la tabla usuarios?'")
    print("   • 'Muéstrame los primeros 10 productos más caros'")
    print("   • '¿Cuál es el promedio de ventas por mes?'")
    print("   • 'Lista todos los empleados del departamento de ventas'")
    print("   • '¿Qué productos se vendieron más este año?'")
    print("   • 'Muéstrame la estructura de las tablas'")
    print()

if __name__ == "__main__":
    main()
'''
    
    try:
        with open('main.py', 'w', encoding='utf-8') as f:
            f.write(main_content)
        print("✅ Archivo principal creado")
        return True
    except Exception as e:
        print(f"❌ Error al crear archivo principal: {e}")
        return False

def test_configuration():
    """Prueba la configuración completa."""
    print("\n🧪 Paso 7: Probando configuración...")
    
    try:
        result = subprocess.run([sys.executable, "-c", """
import os
from dotenv import load_dotenv

load_dotenv()

# Verificar variables de entorno
required_vars = ['DB_HOST', 'DB_PORT', 'DB_NAME', 'DB_USER', 'DB_PASSWORD', 'GROQ_API_KEY']
missing_vars = [var for var in required_vars if not os.getenv(var)]

if missing_vars:
    print(f"❌ Variables faltantes: {', '.join(missing_vars)}")
    exit(1)
else:
    print("✅ Variables de entorno configuradas")

# Verificar conexión MySQL
try:
    from config.database_config import get_database
    db = get_database()
    print("✅ Conexión MySQL exitosa")
except Exception as e:
    print(f"❌ Error MySQL: {e}")
    exit(1)

# Verificar conexión Groq
try:
    from llm.groq_model_config import get_groq_model
    llm = get_groq_model()
    print("✅ Conexión Groq exitosa")
except Exception as e:
    print(f"❌ Error Groq: {e}")
    exit(1)

# Verificar agente
try:
    from agent.groq_sql_agent_working import create_groq_sql_agent
    agent = create_groq_sql_agent()
    print("✅ Agente creado exitosamente")
except Exception as e:
    print(f"❌ Error agente: {e}")
    exit(1)

print("🎉 ¡Todo configurado correctamente!")
        """], capture_output=True, text=True)
        
        print(result.stdout)
        if result.stderr:
            print("Errores:", result.stderr)
        
        return result.returncode == 0
    except Exception as e:
        print(f"❌ Error al probar configuración: {e}")
        return False

def show_final_instructions():
    """Muestra las instrucciones finales."""
    print("\n" + "=" * 60)
    print("🎉 ¡CONFIGURACIÓN COMPLETADA!")
    print("=" * 60)
    print("\n📋 Próximos pasos:")
    print("1. Edita el archivo .env con tus credenciales:")
    print("   - DB_PASSWORD: Tu contraseña de MySQL")
    print("   - GROQ_API_KEY: Tu API key de Groq")
    print("\n2. Obtén tu API key de Groq:")
    print("   - Ve a https://console.groq.com")
    print("   - Regístrate (es gratis)")
    print("   - Ve a 'API Keys' y crea una nueva")
    print("\n3. Ejecuta tu agente:")
    print("   python main.py")
    print("\n💡 Ejemplos de preguntas:")
    print("   - ¿Cuántos usuarios hay?")
    print("   - Muéstrame los productos más caros")
    print("   - ¿Cuál es el promedio de salarios?")
    print("   - Lista las ventas del último mes")
    print("\n🔧 Si hay problemas:")
    print("   python test_connection.py")

def main():
    """Función principal del script completo."""
    print_header()
    
    steps = [
        ("Crear archivo .env", create_env_file),
        ("Instalar dependencias", install_dependencies),
        ("Configurar base de datos", setup_database),
        ("Crear agente funcional", create_working_agent),
        ("Crear archivos de configuración", create_config_files),
        ("Crear archivo principal", create_main_file),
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
    
    print(f"\n📊 Progreso: {completed}/{total} pasos completados")
    
    if completed == total:
        show_final_instructions()
    else:
        print("\n⚠️ Algunos pasos fallaron")
        print("💡 Revisa los errores anteriores")

if __name__ == "__main__":
    main()



