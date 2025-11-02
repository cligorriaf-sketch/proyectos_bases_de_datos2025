# tools/verify_database.py
"""
Script para verificar los datos en la base de datos después de modificaciones.
"""

import os
import sys
from pathlib import Path
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

# Asegurar que el directorio raíz esté en PYTHONPATH
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

load_dotenv()


def get_db_connection():
    """Obtener conexión a la base de datos"""
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            database=os.getenv("DB_NAME", "mi_base_datos"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", "")
        )
        return connection
    except Error as e:
        print(f"❌ Error al conectar: {e}")
        return None


def list_all_tables():
    """Listar todas las tablas en la base de datos"""
    connection = get_db_connection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")
        tables = [table[0] for table in cursor.fetchall()]
        
        print("\n📊 TABLAS DISPONIBLES EN LA BASE DE DATOS:")
        print("=" * 60)
        for i, table in enumerate(tables, 1):
            print(f"  {i}. {table}")
        print("=" * 60)
        
        cursor.close()
        connection.close()
        return tables
    except Error as e:
        print(f"❌ Error: {e}")
        if connection:
            connection.close()


def show_table_data(table_name):
    """Mostrar todos los datos de una tabla"""
    connection = get_db_connection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor(dictionary=True)
        
        # Validar nombre de tabla
        if not all(c.isalnum() or c == '_' for c in table_name):
            print(f"❌ Nombre de tabla inválido: {table_name}")
            return
        
        # Obtener estructura de la tabla
        cursor.execute(f"DESCRIBE `{table_name}`")
        columns = cursor.fetchall()
        column_names = [col['Field'] for col in columns]
        
        # Obtener datos
        cursor.execute(f"SELECT * FROM `{table_name}`")
        rows = cursor.fetchall()
        
        print(f"\n📋 DATOS DE LA TABLA: {table_name}")
        print("=" * 80)
        
        if not rows:
            print("  (La tabla está vacía)")
            cursor.close()
            connection.close()
            return
        
        # Imprimir encabezados
        header = " | ".join([f"{col:20}" for col in column_names])
        print(f"  {header}")
        print("  " + "-" * len(header))
        
        # Imprimir filas
        for row in rows:
            values = [str(row.get(col, 'NULL'))[:20] for col in column_names]
            row_str = " | ".join([f"{val:20}" for val in values])
            print(f"  {row_str}")
        
        print("=" * 80)
        print(f"  Total de registros: {len(rows)}")
        
        cursor.close()
        connection.close()
        
    except Error as e:
        print(f"❌ Error al obtener datos: {e}")
        if connection:
            connection.close()


def show_table_summary():
    """Mostrar un resumen de todas las tablas con conteos"""
    connection = get_db_connection()
    if not connection:
        return
    
    try:
        cursor = connection.cursor()
        cursor.execute("SHOW TABLES")
        tables = [table[0] for table in cursor.fetchall()]
        
        print("\n📊 RESUMEN DE LA BASE DE DATOS")
        print("=" * 60)
        
        for table in tables:
            try:
                cursor.execute(f"SELECT COUNT(*) FROM `{table}`")
                count = cursor.fetchone()[0]
                print(f"  {table:30} → {count:4} registros")
            except Error:
                print(f"  {table:30} → ERROR al contar")
        
        print("=" * 60)
        
        cursor.close()
        connection.close()
        
    except Error as e:
        print(f"❌ Error: {e}")
        if connection:
            connection.close()


def interactive_menu():
    """Menú interactivo para explorar la base de datos"""
    print("\n" + "=" * 60)
    print("🔍 VERIFICADOR DE BASE DE DATOS")
    print("=" * 60)
    
    while True:
        print("\nOpciones:")
        print("  1. Ver resumen de todas las tablas")
        print("  2. Ver datos de una tabla específica")
        print("  3. Listar todas las tablas")
        print("  4. Salir")
        
        choice = input("\nSelecciona una opción (1-4): ").strip()
        
        if choice == '1':
            show_table_summary()
        elif choice == '2':
            tables = list_all_tables()
            if tables:
                table_name = input("\nIngresa el nombre de la tabla: ").strip()
                if table_name in tables:
                    show_table_data(table_name)
                else:
                    print(f"❌ La tabla '{table_name}' no existe")
        elif choice == '3':
            list_all_tables()
        elif choice == '4':
            print("\n👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción inválida")


if __name__ == "__main__":
    # Verificar conexión primero
    print("🔗 Verificando conexión a la base de datos...")
    connection = get_db_connection()
    
    if connection:
        print("✅ Conexión exitosa!")
        db_name = os.getenv("DB_NAME", "mi_base_datos")
        print(f"📊 Base de datos: {db_name}\n")
        
        # Mostrar resumen inicial
        show_table_summary()
        
        # Menú interactivo
        interactive_menu()
    else:
        print("\n❌ No se pudo conectar a la base de datos.")
        print("   Verifica:")
        print("   - Que MySQL esté ejecutándose")
        print("   - Las credenciales en el archivo .env")
        print("   - Que la base de datos exista")



