# tools/query_tool.py
from langchain.tools import Tool
from typing import Optional

def ejecutar_query(db, query: str) -> str:
    """
    Ejecuta una consulta SQL directamente en la base de datos.
    
    Args:
        db: Objeto de conexión a la base de datos
        query: Consulta SQL a ejecutar
        
    Returns:
        Resultado de la consulta o mensaje de error
    """
    try:
        # Validar que la consulta no esté vacía
        if not query or not query.strip():
            return "Error: La consulta SQL no puede estar vacía"
        
        # Ejecutar la consulta
        resultado = db.run(query)
        
        # Si no hay resultado, informar
        if not resultado:
            return "La consulta se ejecutó correctamente pero no devolvió resultados."
        
        return resultado
        
    except Exception as e:
        error_msg = str(e)
        
        # Mensajes de error más específicos
        if "Table" in error_msg and "doesn't exist" in error_msg:
            return f"Error: La tabla especificada no existe. {error_msg}"
        elif "syntax error" in error_msg.lower():
            return f"Error de sintaxis SQL: {error_msg}"
        elif "access denied" in error_msg.lower():
            return f"Error de permisos: No tienes acceso a esta tabla. {error_msg}"
        else:
            return f"Error al ejecutar la consulta: {error_msg}"

def crear_herramienta_query(db):
    """
    Crea una herramienta LangChain para ejecutar consultas SQL.
    
    Args:
        db: Objeto de conexión a la base de datos
        
    Returns:
        Herramienta LangChain configurada
    """
    return Tool(
        name="sql_query",
        description="Ejecuta consultas SQL en la base de datos. Útil para obtener información específica de las tablas.",
        func=lambda query: ejecutar_query(db, query)
    )
