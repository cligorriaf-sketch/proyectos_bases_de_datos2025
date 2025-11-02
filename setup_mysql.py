# setup_mysql.py
"""
Script para configurar automáticamente la base de datos MySQL.
"""

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

def create_database_and_tables():
    """Crea la base de datos y las tablas automáticamente."""
    
    # Cargar variables de entorno
    load_dotenv()
    
    # Obtener configuración
    db_host = os.getenv("DB_HOST", "localhost")
    db_port = int(os.getenv("DB_PORT", "3306"))
    db_name = os.getenv("DB_NAME", "mi_base_datos")
    db_user = os.getenv("DB_USER", "root")
    db_password = os.getenv("DB_PASSWORD", "")
    
    try:
        print(f"🔗 Conectando a MySQL en {db_host}:{db_port}")
        
        # Conectar sin especificar base de datos
        connection = mysql.connector.connect(
            host=db_host,
            port=db_port,
            user=db_user,
            password=db_password
        )
        
        if connection.is_connected():
            print("✅ Conexión a MySQL exitosa")
            cursor = connection.cursor()
            
            # Crear base de datos
            print(f"📊 Creando base de datos '{db_name}'...")
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
            print(f"✅ Base de datos '{db_name}' creada/verificada")
            
            # Usar la base de datos
            cursor.execute(f"USE {db_name}")
            
            # Crear tabla usuarios
            print("👥 Creando tabla usuarios...")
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
            
            # Crear tabla productos
            print("🛍️ Creando tabla productos...")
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
            
            # Crear tabla empleados
            print("👷 Creando tabla empleados...")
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
            
            # Crear tabla ventas
            print("💰 Creando tabla ventas...")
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
            print("📝 Insertando datos de ejemplo...")
            
            # Usuarios
            usuarios_data = [
                ('Juan Pérez', 'juan.perez@email.com', 28),
                ('María García', 'maria.garcia@email.com', 34),
                ('Carlos López', 'carlos.lopez@email.com', 25),
                ('Ana Martínez', 'ana.martinez@email.com', 31),
                ('Luis Rodríguez', 'luis.rodriguez@email.com', 29)
            ]
            
            cursor.execute("DELETE FROM usuarios")  # Limpiar datos existentes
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
            
            cursor.execute("DELETE FROM productos")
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
            
            cursor.execute("DELETE FROM empleados")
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
            
            cursor.execute("DELETE FROM ventas")
            cursor.executemany("""
                INSERT INTO ventas (usuario_id, producto_id, cantidad, precio_total) VALUES (%s, %s, %s, %s)
            """, ventas_data)
            
            # Confirmar cambios
            connection.commit()
            print("✅ Datos insertados correctamente")
            
            # Verificar datos
            cursor.execute("SELECT COUNT(*) FROM usuarios")
            usuarios_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM productos")
            productos_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM empleados")
            empleados_count = cursor.fetchone()[0]
            cursor.execute("SELECT COUNT(*) FROM ventas")
            ventas_count = cursor.fetchone()[0]
            
            print(f"\n📊 Resumen de datos insertados:")
            print(f"   👥 Usuarios: {usuarios_count}")
            print(f"   🛍️ Productos: {productos_count}")
            print(f"   👷 Empleados: {empleados_count}")
            print(f"   💰 Ventas: {ventas_count}")
            
            print("\n🎉 ¡Base de datos configurada correctamente!")
            return True
            
    except Error as e:
        print(f"❌ Error de MySQL: {e}")
        if "Access denied" in str(e):
            print("💡 Verifica tu usuario y contraseña en el archivo .env")
        elif "Can't connect" in str(e):
            print("💡 Verifica que MySQL esté ejecutándose")
        return False
        
    except Exception as e:
        print(f"❌ Error inesperado: {e}")
        return False
        
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()
            print("🔌 Conexión a MySQL cerrada")

if __name__ == "__main__":
    print("🚀 Configurando base de datos MySQL...")
    print("=" * 50)
    
    if create_database_and_tables():
        print("\n✅ ¡Configuración completada!")
        print("💡 Ahora ejecuta: python test_connection.py")
    else:
        print("\n❌ Error en la configuración")
        print("💡 Revisa los errores anteriores")



