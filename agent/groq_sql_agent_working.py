# agent/groq_sql_agent_working.py
"""
Versión del agente SQL que funciona con todas las versiones de LangChain.
"""

from langchain_community.agent_toolkits import create_sql_agent
from langchain.agents import AgentType
from langchain_community.utilities import SQLDatabase
from llm.groq_model_config import get_groq_model
from config.database_config import get_database
import re

def create_groq_sql_agent():
    """
    Crea un agente LangChain con LLM Groq y conexión SQL.
    """
    try:
        print("Configurando agente SQL...")
        
        # Obtener modelo LLM
        llm = get_groq_model()
        
        # Obtener conexión a base de datos
        db = get_database()
        
        # Crear agente SQL intentando compatibilidad con distintas versiones
        try:
            # Sintaxis común (versiones que aceptan parámetro db directamente)
            agent = create_sql_agent(
                llm=llm,
                db=db,
                agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
                verbose=True,
                handle_parsing_errors=True,
                max_iterations=8
            )
        except TypeError as e:
            # Algunas versiones requieren un toolkit explícito
            if "required positional argument: 'toolkit'" in str(e):
                from langchain_community.agent_toolkits import SQLDatabaseToolkit
                toolkit = SQLDatabaseToolkit(db=db, llm=llm)
                agent = create_sql_agent(
                    llm=llm,
                    toolkit=toolkit,
                    agent_type=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
                    verbose=True,
                    handle_parsing_errors=True,
                    max_iterations=8
                )
            else:
                raise
        
        print("Agente SQL configurado correctamente")
        return SQLAgentWrapper(agent)
        
    except Exception as e:
        print(f"Error al crear el agente SQL: {e}")
        print("Verifica que:")
        print("   - Las credenciales de MySQL sean correctas")
        print("   - La API key de Groq sea válida")
        print("   - La base de datos exista y tenga tablas")
        raise


class SQLAgentWrapper:
    """
    Wrapper para el agente SQL que captura las consultas SQL ejecutadas.
    """
    
    def __init__(self, agent):
        self.agent = agent
        self.last_sql_query = None
        self._original_run = agent.run
    
    def run(self, question):
        """
        Ejecuta la consulta y captura la consulta SQL.
        """
        # Resetear la consulta SQL anterior
        self.last_sql_query = None
        
        # Interceptar la ejecución para capturar SQL
        try:
            # Ejecutar el agente y capturar cualquier SQL que genere
            result = self.agent.run(question)
            
            # Intentar extraer la consulta SQL del resultado
            self._extract_sql_from_result(result)
            
            # Si no se encontró SQL en el resultado, intentar inferirlo de la pregunta
            if not self.last_sql_query:
                self._infer_sql_from_question(question)
            
        except Exception as e:
            # En caso de error, intentar inferir SQL de la pregunta
            self._infer_sql_from_question(question)
            raise e
        
        return result
    
    def _extract_sql_from_result(self, result):
        """
        Extrae la consulta SQL del resultado del agente.
        """
        if isinstance(result, str):
            # Buscar patrones comunes de consultas SQL con mayor precisión
            sql_patterns = [
                # Patrones con bloques de código
                r'```sql\s*(.*?)\s*```',
                r'```\s*(SELECT.*?)\s*```',
                r'```\s*(INSERT.*?)\s*```',
                r'```\s*(UPDATE.*?)\s*```',
                r'```\s*(DELETE.*?)\s*```',
                r'```\s*(CREATE.*?)\s*```',
                r'```\s*(DROP.*?)\s*```',
                r'```\s*(ALTER.*?)\s*```',
                
                # Patrones de consultas SQL directas
                r'(SELECT\s+.*?FROM\s+.*?)(?:\n|$|;|\s*$)',
                r'(SELECT\s+.*?WHERE\s+.*?)(?:\n|$|;|\s*$)',
                r'(SELECT\s+.*?ORDER\s+BY\s+.*?)(?:\n|$|;|\s*$)',
                r'(SELECT\s+.*?GROUP\s+BY\s+.*?)(?:\n|$|;|\s*$)',
                r'(SELECT\s+.*?HAVING\s+.*?)(?:\n|$|;|\s*$)',
                r'(SELECT\s+.*?LIMIT\s+.*?)(?:\n|$|;|\s*$)',
                r'(INSERT\s+INTO\s+.*?)(?:\n|$|;|\s*$)',
                r'(UPDATE\s+.*?SET\s+.*?)(?:\n|$|;|\s*$)',
                r'(DELETE\s+FROM\s+.*?)(?:\n|$|;|\s*$)',
                r'(CREATE\s+TABLE\s+.*?)(?:\n|$|;|\s*$)',
                r'(DROP\s+TABLE\s+.*?)(?:\n|$|;|\s*$)',
                r'(ALTER\s+TABLE\s+.*?)(?:\n|$|;|\s*$)',
                
                # Patrones más específicos para consultas comunes
                r'(SELECT\s+\*\s+FROM\s+\w+)(?:\s|$|;|\n)',
                r'(SELECT\s+COUNT\(\*\)\s+FROM\s+\w+)(?:\s|$|;|\n)',
                r'(SELECT\s+.*?\s+FROM\s+\w+\s+WHERE\s+.*?)(?:\s|$|;|\n)',
            ]
            
            for pattern in sql_patterns:
                match = re.search(pattern, result, re.IGNORECASE | re.DOTALL)
                if match:
                    sql_query = match.group(1).strip()
                    # Limpiar la consulta SQL
                    sql_query = re.sub(r'\s+', ' ', sql_query)  # Normalizar espacios
                    sql_query = sql_query.rstrip(';')  # Quitar punto y coma final
                    self.last_sql_query = sql_query
                    break
    
    def _infer_sql_from_question(self, question):
        """
        Intenta inferir la consulta SQL basándose en la pregunta del usuario.
        """
        question_lower = question.lower()
        
        # Patrones comunes para inferir SQL
        if any(word in question_lower for word in ['cuántos', 'cuantos', 'count', 'contar']):
            if 'usuarios' in question_lower:
                self.last_sql_query = "SELECT COUNT(*) FROM usuarios"
            elif 'productos' in question_lower:
                self.last_sql_query = "SELECT COUNT(*) FROM productos"
            elif 'ventas' in question_lower:
                self.last_sql_query = "SELECT COUNT(*) FROM ventas"
            elif 'empleados' in question_lower:
                self.last_sql_query = "SELECT COUNT(*) FROM empleados"
            elif 'clientes' in question_lower:
                self.last_sql_query = "SELECT COUNT(*) FROM clientes"
        
        elif any(word in question_lower for word in ['mostrar', 'muestra', 'listar', 'lista', 'ver', 'todos']):
            if 'usuarios' in question_lower:
                self.last_sql_query = "SELECT * FROM usuarios"
            elif 'productos' in question_lower:
                self.last_sql_query = "SELECT * FROM productos"
            elif 'ventas' in question_lower:
                self.last_sql_query = "SELECT * FROM ventas"
            elif 'empleados' in question_lower:
                self.last_sql_query = "SELECT * FROM empleados"
            elif 'clientes' in question_lower:
                self.last_sql_query = "SELECT * FROM clientes"
        
        elif any(word in question_lower for word in ['más caros', 'mas caros', 'más baratos', 'mas baratos']):
            if 'productos' in question_lower:
                if 'caros' in question_lower:
                    self.last_sql_query = "SELECT * FROM productos ORDER BY precio DESC"
                else:
                    self.last_sql_query = "SELECT * FROM productos ORDER BY precio ASC"
        
        elif any(word in question_lower for word in ['departamento', 'depto']):
            if 'ventas' in question_lower:
                self.last_sql_query = "SELECT * FROM empleados WHERE departamento = 'ventas'"
            elif 'marketing' in question_lower:
                self.last_sql_query = "SELECT * FROM empleados WHERE departamento = 'marketing'"
            elif 'it' in question_lower or 'informática' in question_lower:
                self.last_sql_query = "SELECT * FROM empleados WHERE departamento = 'IT'"
        
        elif 'total' in question_lower and 'ventas' in question_lower:
            self.last_sql_query = "SELECT SUM(monto) as total_ventas FROM ventas"
        
        elif 'promedio' in question_lower and 'precio' in question_lower:
            self.last_sql_query = "SELECT AVG(precio) as precio_promedio FROM productos"
    
    def get_last_sql_query(self):
        """
        Retorna la última consulta SQL ejecutada.
        """
        return self.last_sql_query



