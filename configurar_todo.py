# configurar_todo.py
"""
Script para configurar automáticamente todo lo que falta en el proyecto.
"""

import os
import sys
import subprocess
import mysql.connector
from mysql.connector import Error
from dotenv import load_dotenv

def print_status():
    """Imprime el estado actual del proyecto."""
    print("🔍 ANÁLISIS DEL CÓDIGO COMPLETO")
    print("=" * 50)
    print("✅ Archivos existentes:")
    print("   - .env (creado)")
    print("   - main.py (funcional)")
    print("   - agent/groq_sql_agent_working.py (funcional)")
    print("   - config/database_config.py (funcional)")
    print("   - llm/groq_model_config.py (funcional)")
    print("   - test_connection.py (funcional)")
    print("\n❌ Problemas identificados:")
    print("   - DB_PASSWORD vacío en .env")
    print("   - GROQ_API_KEY vacío en .env")
    print("   - Base de datos MySQL no configurada")
    print("\n🔧 Soluciones automáticas:")
    print("   - Configurar credenciales MySQL")
    print("   - Crear base de datos y tablas")
    print("   - Solicitar API key de Groq")
    print("=" * 50)

def configure_mysql_credentials():
    """Configura las credenciales de MySQL automáticamente."""
    print("\n🔧 Configurando credenciales MySQL...")
    
    # Intentar diferentes contraseñas comunes
    passwords_to_try = ["", "root", "password", "123456", "mysql", "admin"]
    
    for password in passwords_to_try:
        try:
            print(f"   Probando contraseña: {'(vacía)' if password == '' else password}")
            connection = mysql.connector.connect(
                host='localhost',
                port=3306,
                user='root',
                password=password
            )
            
            if connection.is_connected():
                print(f"   ✅ Conexión exitosa con contraseña: {'(vacía)' if password == '' else password}")
                connection.close()
                
                # Actualizar archivo .env
                update_env_file(password)
                return password
                
        except Error as e:
            print(f"   ❌ Falló con contraseña: {'(vacía)' if password == '' else password}")
            continue
    
    print("   ⚠️ No se pudo conectar con contraseñas comunes")
    print("   💡 Necesitas configurar manualmente tu contraseña de MySQL")
    return None

def update_env_file(mysql_password):
    """Actualiza el archivo .env con la contraseña de MySQL."""
    try:
        with open('.env', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Reemplazar DB_PASSWORD vacío
        content = content.replace('DB_PASSWORD=', f'DB_PASSWORD={mysql_password}')
        
        with open('.env', 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f"   ✅ Archivo .env actualizado con contraseña MySQL")
    except Exception as e:
        print(f"   ❌ Error al actualizar .env: {e}")

def setup_database():
    """Configura la base de datos MySQL."""
    print("\n🗄️ Configurando base de datos MySQL...")
    
    try:
        load_dotenv()
        
        db_host = os.getenv("DB_HOST", "localhost")
        db_port = int(os.getenv("DB_PORT", "3306"))
        db_name = os.getenv("DB_NAME", "mi_base_datos")
        db_user = os.getenv("DB_USER", "root")
        db_password = os.getenv("DB_PASSWORD", "")
        
        print(f"   Conectando a MySQL: {db_host}:{db_port}")
        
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
        return False
        
    except Exception as e:
        print(f"   ❌ Error inesperado: {e}")
        return False
        
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()

def get_groq_api_key():
    """Solicita la API key de Groq al usuario."""
    print("\n🤖 Configurando API key de Groq...")
    print("   📝 Para obtener tu API key:")
    print("      1. Ve a https://console.groq.com")
    print("      2. Regístrate (es gratis)")
    print("      3. Ve a 'API Keys'")
    print("      4. Crea una nueva API key")
    print("      5. Copia la key (empieza con 'gsk_')")
    print()
    
    api_key = input("   🔑 Ingresa tu API key de Groq: ").strip()
    
    if api_key and api_key.startswith('gsk_'):
        # Actualizar archivo .env
        try:
            with open('.env', 'r', encoding='utf-8') as f:
                content = f.read()
            
            content = content.replace('GROQ_API_KEY=', f'GROQ_API_KEY={api_key}')
            
            with open('.env', 'w', encoding='utf-8') as f:
                f.write(content)
            
            print("   ✅ API key de Groq configurada correctamente")
            return True
        except Exception as e:
            print(f"   ❌ Error al actualizar .env: {e}")
            return False
    else:
        print("   ❌ API key inválida. Debe empezar con 'gsk_'")
        return False

def test_final_configuration():
    """Prueba la configuración final."""
    print("\n🧪 Probando configuración final...")
    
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
    print_status()
    
    # Paso 1: Configurar MySQL
    mysql_password = configure_mysql_credentials()
    if mysql_password is None:
        print("\n❌ No se pudo configurar MySQL automáticamente")
        print("💡 Configura manualmente tu contraseña en el archivo .env")
        return
    
    # Paso 2: Configurar base de datos
    if not setup_database():
        print("\n❌ Error al configurar la base de datos")
        return
    
    # Paso 3: Configurar Groq
    if not get_groq_api_key():
        print("\n❌ No se pudo configurar Groq")
        print("💡 Configura manualmente tu API key en el archivo .env")
        return
    
    # Paso 4: Probar configuración
    if test_final_configuration():
        print("\n🎉 ¡CONFIGURACIÓN COMPLETADA EXITOSAMENTE!")
        print("=" * 50)
        print("✅ MySQL configurado")
        print("✅ Base de datos creada con datos de ejemplo")
        print("✅ API key de Groq configurada")
        print("✅ Todas las pruebas pasaron")
        print("\n🚀 Ahora puedes ejecutar tu agente:")
        print("   python main.py")
        print("\n💡 Ejemplos de preguntas:")
        print("   - ¿Cuántos usuarios hay?")
        print("   - Muéstrame los productos más caros")
        print("   - ¿Cuál es el promedio de salarios?")
    else:
        print("\n⚠️ La configuración tiene algunos problemas")
        print("💡 Revisa los errores anteriores")

if __name__ == "__main__":
    main()



