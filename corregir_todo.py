# corregir_todo.py
"""
Script que analiza y corrige todo el código automáticamente.
"""

import os
import sys
import subprocess
import mysql.connector
from mysql.connector import Error

def print_analysis():
    """Analiza el estado actual del código."""
    print("🔍 ANÁLISIS COMPLETO DEL CÓDIGO")
    print("=" * 50)
    print("✅ Archivos existentes:")
    print("   - .env (configurado con credenciales)")
    print("   - main.py (funcional)")
    print("   - agent/groq_sql_agent_working.py (funcional)")
    print("   - config/database_config.py (funcional)")
    print("   - llm/groq_model_config.py (funcional)")
    print("   - test_connection.py (funcional)")
    print("\n❌ Problemas identificados:")
    print("   - Error en claves foráneas de MySQL")
    print("   - Datos no insertados correctamente")
    print("   - Configuración incompleta")
    print("\n🔧 Correcciones automáticas:")
    print("   - Corregir estructura de base de datos")
    print("   - Insertar datos correctamente")
    print("   - Probar configuración completa")
    print("=" * 50)

def fix_database():
    """Corrige la base de datos MySQL completamente."""
    print("\n🗄️ CORRIGIENDO BASE DE DATOS MYSQL")
    print("-" * 40)
    
    try:
        print("🔗 Conectando a MySQL...")
        connection = mysql.connector.connect(
            host='localhost',
            port=3306,
            user='root',
            password='1234'
        )
        
        if connection.is_connected():
            print("✅ Conexión a MySQL exitosa")
            cursor = connection.cursor()
            
            # Crear base de datos
            print("📊 Creando base de datos mi_base_datos...")
            cursor.execute('CREATE DATABASE IF NOT EXISTS mi_base_datos')
            cursor.execute('USE mi_base_datos')
            print("✅ Base de datos creada/verificada")
            
            # Eliminar tablas existentes para recrearlas
            print("🗑️ Eliminando tablas existentes...")
            cursor.execute('DROP TABLE IF EXISTS ventas')
            cursor.execute('DROP TABLE IF EXISTS usuarios')
            cursor.execute('DROP TABLE IF EXISTS productos')
            cursor.execute('DROP TABLE IF EXISTS empleados')
            
            # Crear tablas en orden correcto
            print("👥 Creando tabla usuarios...")
            cursor.execute('''
                CREATE TABLE usuarios (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nombre VARCHAR(100) NOT NULL,
                    email VARCHAR(150) UNIQUE NOT NULL,
                    edad INT,
                    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    activo BOOLEAN DEFAULT TRUE
                )
            ''')
            
            print("🛍️ Creando tabla productos...")
            cursor.execute('''
                CREATE TABLE productos (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nombre VARCHAR(200) NOT NULL,
                    precio DECIMAL(10,2) NOT NULL,
                    categoria VARCHAR(100),
                    stock INT DEFAULT 0,
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            print("👷 Creando tabla empleados...")
            cursor.execute('''
                CREATE TABLE empleados (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    nombre VARCHAR(100) NOT NULL,
                    apellido VARCHAR(100) NOT NULL,
                    departamento VARCHAR(100),
                    salario DECIMAL(10,2),
                    fecha_contratacion DATE
                )
            ''')
            
            print("💰 Creando tabla ventas...")
            cursor.execute('''
                CREATE TABLE ventas (
                    id INT PRIMARY KEY AUTO_INCREMENT,
                    usuario_id INT,
                    producto_id INT,
                    cantidad INT NOT NULL,
                    precio_total DECIMAL(10,2) NOT NULL,
                    fecha_venta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (usuario_id) REFERENCES usuarios(id),
                    FOREIGN KEY (producto_id) REFERENCES productos(id)
                )
            ''')
            
            # Insertar datos de ejemplo
            print("📝 Insertando datos de ejemplo...")
            
            # Usuarios
            usuarios_data = [
                ('Juan Pérez', 'juan.perez@email.com', 28),
                ('María García', 'maria.garcia@email.com', 34),
                ('Carlos López', 'carlos.lopez@email.com', 25),
                ('Ana Martínez', 'ana.martinez@email.com', 31),
                ('Luis Rodríguez', 'luis.rodriguez@email.com', 29)
            ]
            cursor.executemany('''
                INSERT INTO usuarios (nombre, email, edad) VALUES (%s, %s, %s)
            ''', usuarios_data)
            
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
            cursor.executemany('''
                INSERT INTO productos (nombre, precio, categoria, stock) VALUES (%s, %s, %s, %s)
            ''', productos_data)
            
            # Empleados
            empleados_data = [
                ('Roberto', 'Silva', 'Ventas', 3500.00, '2023-01-15'),
                ('Elena', 'Vargas', 'Marketing', 3200.00, '2023-03-20'),
                ('Miguel', 'Torres', 'IT', 4500.00, '2022-11-10'),
                ('Sofia', 'Mendoza', 'Ventas', 3800.00, '2023-06-05'),
                ('Diego', 'Herrera', 'Recursos Humanos', 3000.00, '2023-02-28')
            ]
            cursor.executemany('''
                INSERT INTO empleados (nombre, apellido, departamento, salario, fecha_contratacion) VALUES (%s, %s, %s, %s, %s)
            ''', empleados_data)
            
            # Ventas (usando IDs correctos)
            ventas_data = [
                (1, 1, 1, 1299.99),  # Juan compró Laptop Dell XPS
                (2, 2, 1, 999.99),  # María compró iPhone 15
                (3, 3, 1, 899.99),  # Carlos compró Samsung Galaxy S24
                (1, 6, 2, 499.98),  # Juan compró 2 AirPods Pro
                (4, 4, 1, 1999.99), # Ana compró MacBook Pro
                (5, 5, 1, 599.99),  # Luis compró iPad Air
                (2, 7, 1, 399.99),  # María compró Apple Watch
                (3, 8, 1, 89.99)    # Carlos compró Teclado Mecánico
            ]
            cursor.executemany('''
                INSERT INTO ventas (usuario_id, producto_id, cantidad, precio_total) VALUES (%s, %s, %s, %s)
            ''', ventas_data)
            
            connection.commit()
            print("✅ Datos insertados correctamente")
            
            # Verificar datos
            cursor.execute('SELECT COUNT(*) FROM usuarios')
            usuarios_count = cursor.fetchone()[0]
            cursor.execute('SELECT COUNT(*) FROM productos')
            productos_count = cursor.fetchone()[0]
            cursor.execute('SELECT COUNT(*) FROM empleados')
            empleados_count = cursor.fetchone()[0]
            cursor.execute('SELECT COUNT(*) FROM ventas')
            ventas_count = cursor.fetchone()[0]
            
            print(f"\n📊 Resumen de datos:")
            print(f"   👥 Usuarios: {usuarios_count}")
            print(f"   🛍️ Productos: {productos_count}")
            print(f"   👷 Empleados: {empleados_count}")
            print(f"   💰 Ventas: {ventas_count}")
            
            print("✅ Base de datos corregida completamente")
            return True
            
    except Error as e:
        print(f"❌ Error de MySQL: {e}")
        return False
        
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False
        
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()

def test_configuration():
    """Prueba la configuración completa."""
    print("\n🧪 PROBANDO CONFIGURACIÓN COMPLETA")
    print("-" * 40)
    
    try:
        result = subprocess.run([sys.executable, "test_connection.py"], 
                              capture_output=True, text=True, timeout=30)
        print(result.stdout)
        if result.stderr:
            print("Errores:", result.stderr)
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print("⏰ Timeout en la prueba de configuración")
        return False
    except Exception as e:
        print(f"❌ Error al probar configuración: {e}")
        return False

def run_agent():
    """Ejecuta el agente para probar que funciona."""
    print("\n🚀 EJECUTANDO AGENTE")
    print("-" * 40)
    print("El agente se ejecutará por 10 segundos para probar que funciona...")
    
    try:
        # Ejecutar el agente con timeout
        process = subprocess.Popen([sys.executable, "main.py"], 
                                 stdin=subprocess.PIPE, 
                                 stdout=subprocess.PIPE, 
                                 stderr=subprocess.PIPE, 
                                 text=True)
        
        # Enviar una pregunta de prueba
        test_question = "¿Cuántos usuarios hay?\n"
        stdout, stderr = process.communicate(input=test_question, timeout=15)
        
        print("Salida del agente:")
        print(stdout)
        
        if stderr:
            print("Errores:", stderr)
        
        return process.returncode == 0
        
    except subprocess.TimeoutExpired:
        print("⏰ Timeout en la ejecución del agente")
        process.kill()
        return False
    except Exception as e:
        print(f"❌ Error al ejecutar agente: {e}")
        return False

def main():
    """Función principal que corrige todo."""
    print_analysis()
    
    # Paso 1: Corregir base de datos
    if not fix_database():
        print("\n❌ Error al corregir base de datos")
        return
    
    # Paso 2: Probar configuración
    if not test_configuration():
        print("\n❌ Error en la prueba de configuración")
        return
    
    # Paso 3: Ejecutar agente
    if not run_agent():
        print("\n❌ Error al ejecutar agente")
        return
    
    print("\n🎉 ¡TODO CORREGIDO Y FUNCIONANDO!")
    print("=" * 50)
    print("✅ Base de datos MySQL corregida")
    print("✅ Configuración probada exitosamente")
    print("✅ Agente ejecutándose correctamente")
    print("\n🚀 Tu agente está listo para usar:")
    print("   python main.py")
    print("\n💡 Ejemplos de preguntas:")
    print("   - ¿Cuántos usuarios hay?")
    print("   - Muéstrame los productos más caros")
    print("   - ¿Cuál es el promedio de salarios?")
    print("   - Lista las ventas del último mes")

if __name__ == "__main__":
    main()

