# config/database_config.py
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
   • Ejecuta el script sql/setup_database.sql en MySQL Workbench
   • Verifica el nombre de la base de datos en .env
        """
    
    elif "table" in error_msg and "doesn't exist" in error_msg:
        return """
❌ Tabla no encontrada:
   • La tabla especificada no existe en la base de datos
   • Ejecuta el script sql/setup_database.sql para crear las tablas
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
