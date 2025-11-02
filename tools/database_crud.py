# tools/database_crud.py
"""
Módulo para operaciones CRUD (Create, Read, Update, Delete) en la base de datos.
"""

import os
from typing import List, Dict, Optional, Tuple
from dotenv import load_dotenv
import mysql.connector
from mysql.connector import Error

load_dotenv()

def get_db_connection():
    """Obtiene una conexión directa a MySQL para operaciones CRUD."""
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            port=int(os.getenv("DB_PORT", "3306")),
            database=os.getenv("DB_NAME", "mi_base_datos"),
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", ""),
            autocommit=False
        )
        return connection
    except Error as e:
        raise Exception(f"Error al conectar a la base de datos: {e}")


def get_all_tables() -> List[str]:
    """
    Obtiene la lista de todas las tablas en la base de datos.
    """
    try:
        connection = get_db_connection()
        cursor = connection.cursor()
        
        cursor.execute("SHOW TABLES")
        tables = [table[0] for table in cursor.fetchall()]
        
        cursor.close()
        connection.close()
        
        return tables
    except Error as e:
        raise Exception(f"Error al obtener tablas: {e}")


def get_table_structure(table_name: str) -> List[Dict]:
    """
    Obtiene la estructura de una tabla (columnas y tipos).
    """
    try:
        # Validar nombre de tabla para prevenir SQL injection
        if not all(c.isalnum() or c == '_' for c in table_name):
            raise ValueError(f"Nombre de tabla inválido: {table_name}")
        
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        cursor.execute(f"DESCRIBE `{table_name}`")
        columns = cursor.fetchall()
        
        # Extraer información relevante
        structure = []
        for col in columns:
            structure.append({
                'Field': col['Field'],
                'Type': col['Type'],
                'Null': col['Null'],
                'Key': col['Key'],
                'Default': col['Default'],
                'Extra': col['Extra']
            })
        
        cursor.close()
        connection.close()
        
        return structure
    except Error as e:
        raise Exception(f"Error al obtener estructura de tabla: {e}")


def get_table_data(table_name: str, limit: int = 1000) -> Tuple[List[Dict], List[str]]:
    """
    Obtiene todos los datos de una tabla.
    
    Returns:
        Tuple con (datos, nombres_de_columnas)
    """
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)
        
        if not all(c.isalnum() or c == '_' for c in table_name):
            raise ValueError(f"Nombre de tabla inválido: {table_name}")
        
        query = f"SELECT * FROM `{table_name}` LIMIT {limit}"
        cursor.execute(query)
        data = cursor.fetchall()
        
        # Obtener nombres de columnas
        if data:
            column_names = list(data[0].keys())
        else:
            # Si no hay datos, obtener columnas de la estructura
            column_names = [col['Field'] for col in get_table_structure(table_name)]
        
        cursor.close()
        connection.close()
        
        return data, column_names
    except Error as e:
        raise Exception(f"Error al obtener datos de la tabla: {e}")


def insert_record(table_name: str, data: Dict) -> int:
    """
    Inserta un nuevo registro en la tabla.
    
    Returns:
        ID del registro insertado
    """
    try:
        # Validar nombre de tabla
        if not all(c.isalnum() or c == '_' for c in table_name):
            raise ValueError(f"Nombre de tabla inválido: {table_name}")
        
        connection = get_db_connection()
        cursor = connection.cursor()
        
        # Construir query INSERT usando parámetros seguros
        columns = list(data.keys())
        values = list(data.values())
        placeholders = ', '.join(['%s'] * len(values))
        # Escapar nombres de columnas
        columns_str = ', '.join([f"`{col}`" for col in columns])
        
        query = f"INSERT INTO `{table_name}` ({columns_str}) VALUES ({placeholders})"
        cursor.execute(query, values)
        
        connection.commit()
        record_id = cursor.lastrowid
        
        cursor.close()
        connection.close()
        
        return record_id
    except Error as e:
        raise Exception(f"Error al insertar registro: {e}")


def update_record(table_name: str, record_id: int, id_column: str, data: Dict) -> bool:
    """
    Actualiza un registro existente.
    
    Args:
        table_name: Nombre de la tabla
        record_id: ID del registro a actualizar
        id_column: Nombre de la columna ID (ej: 'id', 'id_cliente', 'id_producto')
        data: Diccionario con los campos a actualizar
    """
    try:
        # Validar que data no esté vacío
        if not data:
            raise ValueError("No hay campos para actualizar")
        
        # Validar nombres para prevenir SQL injection
        if not all(c.isalnum() or c == '_' for c in table_name):
            raise ValueError(f"Nombre de tabla inválido: {table_name}")
        if not all(c.isalnum() or c == '_' for c in id_column):
            raise ValueError(f"Nombre de columna inválido: {id_column}")
        
        # Asegurar que record_id sea int
        if not isinstance(record_id, int):
            try:
                record_id = int(record_id)
            except (ValueError, TypeError):
                raise ValueError(f"ID de registro inválido: {record_id}")
        
        connection = get_db_connection()
        cursor = None
        
        try:
            connection.autocommit = False
            cursor = connection.cursor()
            
            # Construir query UPDATE usando parámetros seguros
            if not data:
                return False
            
            set_clause = ', '.join([f"`{key}` = %s" for key in data.keys()])
            values = list(data.values())
            values.append(record_id)
            
            query = f"UPDATE `{table_name}` SET {set_clause} WHERE `{id_column}` = %s"
            cursor.execute(query, values)
            affected_rows = cursor.rowcount
            connection.commit()
            
            return affected_rows > 0
            
        except Exception as e:
            if connection:
                try:
                    connection.rollback()
                except:
                    pass
            raise
        finally:
            if cursor:
                cursor.close()
            if connection:
                connection.close()
    except Error as e:
        raise Exception(f"Error al actualizar registro: {e}")


def delete_record(table_name: str, record_id: int, id_column: str) -> bool:
    """
    Elimina un registro de la tabla.
    
    Args:
        table_name: Nombre de la tabla
        record_id: ID del registro a eliminar
        id_column: Nombre de la columna ID
    """
    try:
        # Validar nombres para prevenir SQL injection
        if not all(c.isalnum() or c == '_' for c in table_name):
            raise ValueError(f"Nombre de tabla inválido: {table_name}")
        if not all(c.isalnum() or c == '_' for c in id_column):
            raise ValueError(f"Nombre de columna inválido: {id_column}")
        
        connection = get_db_connection()
        cursor = connection.cursor()
        
        query = f"DELETE FROM `{table_name}` WHERE `{id_column}` = %s"
        cursor.execute(query, (record_id,))
        
        connection.commit()
        affected_rows = cursor.rowcount
        
        cursor.close()
        connection.close()
        
        return affected_rows > 0
    except Error as e:
        raise Exception(f"Error al eliminar registro: {e}")


def get_primary_key_column(table_name: str) -> Optional[str]:
    """
    Obtiene el nombre de la columna de clave primaria de una tabla.
    """
    try:
        structure = get_table_structure(table_name)
        for col in structure:
            if col['Key'] == 'PRI':
                return col['Field']
        return None
    except Exception as e:
        raise Exception(f"Error al obtener clave primaria: {e}")

