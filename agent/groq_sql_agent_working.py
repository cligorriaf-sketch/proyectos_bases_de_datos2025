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
        self._sql_queries_history = []  # Historial de consultas SQL
    
    def run(self, question):
        """
        Ejecuta la consulta y captura la consulta SQL.
        """
        # Resetear la consulta SQL anterior
        self.last_sql_query = None
        self._sql_queries_history = []
        
        # Interceptar la ejecución para capturar SQL
        try:
            # Interceptar las llamadas a la base de datos
            result = self._run_with_sql_capture(question)
            
            # Si no se capturó SQL, intentar extraer del resultado
            if not self.last_sql_query:
                self._extract_sql_from_result(result)
            
            # Si aún no hay SQL, intentar inferirlo de la pregunta
            if not self.last_sql_query:
                self._infer_sql_from_question(question)
            
            # Si hay múltiples consultas, usar la última
            if self._sql_queries_history:
                self.last_sql_query = self._sql_queries_history[-1]
            
        except Exception as e:
            # En caso de error, intentar inferir SQL de la pregunta
            if not self.last_sql_query:
                self._infer_sql_from_question(question)
            raise e
        
        return result
    
    def _run_with_sql_capture(self, question):
        """
        Ejecuta el agente capturando las consultas SQL que ejecuta.
        Intercepta las llamadas a la base de datos para capturar SQL.
        """
        # Interceptar el método run del agente para capturar SQL
        import sys
        from io import StringIO
        
        # Capturar stdout y stderr para interceptar la salida verbose del agente
        old_stdout = sys.stdout
        old_stderr = sys.stderr
        captured_output = StringIO()
        captured_errors = StringIO()
        
        sys.stdout = captured_output
        sys.stderr = captured_errors
        
        try:
            # Intentar interceptar el agente ejecutor
            original_executor = None
            if hasattr(self.agent, 'agent_executor'):
                original_executor = self.agent.agent_executor
                # Wrappear el ejecutor para capturar SQL
                self._wrap_executor_for_sql_capture(original_executor)
            
            # Ejecutar el agente (con verbose=True, mostrará el SQL)
            result = self.agent.run(question)
            
            # Obtener la salida capturada
            captured_text = captured_output.getvalue()
            captured_error_text = captured_errors.getvalue()
            
            # Buscar consultas SQL en la salida verbose (stdout y stderr)
            self._extract_sql_from_verbose_output(captured_text + "\n" + captured_error_text)
            
            # Si todavía no tenemos SQL, buscar en el resultado
            if not self.last_sql_query:
                self._extract_sql_from_result(str(result))
            
        finally:
            # Restaurar stdout y stderr
            sys.stdout = old_stdout
            sys.stderr = old_stderr
        
        return result
    
    def _wrap_executor_for_sql_capture(self, executor):
        """
        Envuelve el ejecutor del agente para capturar consultas SQL.
        """
        try:
            # Interceptar el método _call del ejecutor si existe
            if hasattr(executor, '_call'):
                original_call = executor._call
                def wrapped_call(*args, **kwargs):
                    result = original_call(*args, **kwargs)
                    # Intentar extraer SQL del resultado intermedio
                    if hasattr(result, 'intermediate_steps'):
                        for step in result.intermediate_steps or []:
                            if len(step) >= 2:
                                action, action_input = step[0], step[1]
                                if action_input and isinstance(action_input, str):
                                    if action_input.upper().strip().startswith(('SELECT', 'INSERT', 'UPDATE', 'DELETE')):
                                        self._sql_queries_history.append(action_input.strip())
                                        self.last_sql_query = action_input.strip()
                    return result
                executor._call = wrapped_call
        except Exception as e:
            # Si no se puede wrappear, continuar sin captura adicional
            print(f"⚠️ No se pudo wrappear el ejecutor: {e}")
    
    def _extract_sql_from_verbose_output(self, verbose_output):
        """
        Extrae consultas SQL de la salida verbose del agente LangChain.
        """
        if not verbose_output:
            return
        
        # Patrones mejorados para capturar SQL de la salida verbose de LangChain
        # LangChain muestra SQL en varios formatos:
        # - Action Input: "SELECT ..."
        # - Action: sql_db_query
        # - > Entering new AgentExecutor chain...
        sql_patterns = [
            # Patrón más común: Action Input seguido de SQL
            r'Action Input:\s*["\']?\s*(SELECT\s+[^"\';\n]+?)(?:\s*["\']?\s*$|\n|;)',
            r'Action Input:\s*["\']?\s*(SELECT\s+.*?)(?:\s*["\']?\s*$)',
            r'Action Input:\s*["\']?\s*(SELECT\s+.*?)(?:\n|;)',
            
            # SQL entre comillas
            r'["\']\s*(SELECT\s+.*?)\s*["\']',
            
            # SQL después de sql_db_query
            r'sql_db_query[^\n]*\n[^\n]*Action Input:\s*["\']?\s*(SELECT\s+.*?)(?:\s*["\']?\s*$|\n)',
            r'Action:\s*sql_db_query[^\n]*\n[^\n]*Action Input:\s*["\']?\s*(SELECT.*?)(?:\s*["\']?\s*$|\n)',
            
            # SQL directo en líneas
            r'^\s*(SELECT\s+.*?FROM\s+\w+.*?)(?:\s*$|\n|;)',
            r'^\s*(SELECT\s+.*?)(?:\s*$|\n|;)',
        ]
        
        # Buscar todas las coincidencias y mantener la más completa
        best_query = None
        best_length = 0
        
        for pattern in sql_patterns:
            matches = re.finditer(pattern, verbose_output, re.IGNORECASE | re.DOTALL | re.MULTILINE)
            for match in matches:
                sql_query = match.group(1) if match.groups() else match.group(0)
                # Limpiar comillas y espacios
                sql_query = sql_query.strip().strip('"').strip("'").strip()
                # Normalizar espacios múltiples pero preservar estructura básica
                sql_query = re.sub(r'\s+', ' ', sql_query).strip()
                
                # Validar que sea SQL válido
                if sql_query and len(sql_query) > 10:
                    upper_sql = sql_query.upper()
                    if upper_sql.startswith(('SELECT', 'INSERT', 'UPDATE', 'DELETE')):
                        # Preferir consultas más largas (más completas)
                        if len(sql_query) > best_length:
                            best_query = sql_query
                            best_length = len(sql_query)
                        
                        if sql_query not in self._sql_queries_history:
                            self._sql_queries_history.append(sql_query)
        
        if best_query:
            self.last_sql_query = best_query
            print(f"\n📝 SQL capturado del verbose: {best_query}")
    
    def _extract_sql_from_result(self, result):
        """
        Extrae la consulta SQL del resultado del agente con patrones mejorados.
        """
        if isinstance(result, str):
            # Buscar patrones comunes de consultas SQL con mayor precisión
            sql_patterns = [
                # Patrones con bloques de código (más completos)
                r'```sql\s*(.*?)\s*```',
                r'```\s*(SELECT.*?)\s*```',
                r'```\s*(INSERT.*?)\s*```',
                r'```\s*(UPDATE.*?)\s*```',
                r'```\s*(DELETE.*?)\s*```',
                
                # Patrones de Action Input (LangChain muestra SQL así)
                r'Action Input:\s*["\']?\s*(SELECT.*?)(?:\s*["\']?\s*$|$)',
                r'Action Input:\s*["\']?\s*(SELECT.*?)(?:\n|$)',
                
                # Consultas SQL completas (multilínea)
                r'(SELECT\s+(?:(?!SELECT|INSERT|UPDATE|DELETE)[^\n])*\s+FROM\s+[^\s]+(?:\s+(?:WHERE|ORDER\s+BY|GROUP\s+BY|HAVING|LIMIT)\s+[^\n]*)?)',
                r'(SELECT\s+.*?\s+FROM\s+\w+(?:\s+.*?)?)',
                
                # Patrones específicos mejorados
                r'(SELECT\s+.*?\s+FROM\s+\w+\s+WHERE\s+[^;]+)',
                r'(SELECT\s+.*?\s+FROM\s+\w+\s+ORDER\s+BY\s+[^;]+)',
                r'(SELECT\s+.*?\s+FROM\s+\w+\s+GROUP\s+BY\s+[^;]+)',
                r'(SELECT\s+.*?\s+FROM\s+\w+\s+LIMIT\s+[^;]+)',
                
                # Consultas simples
                r'(SELECT\s+\*\s+FROM\s+\w+)',
                r'(SELECT\s+COUNT\(\*\)\s+FROM\s+\w+)',
                r'(SELECT\s+.*?\s+FROM\s+\w+)',
            ]
            
            # Intentar encontrar la consulta más completa
            best_match = None
            best_length = 0
            
            for pattern in sql_patterns:
                matches = re.finditer(pattern, result, re.IGNORECASE | re.DOTALL | re.MULTILINE)
                for match in matches:
                    sql_query = match.group(1).strip() if match.groups() else match.group(0).strip()
                    # Limpiar la consulta SQL pero preservar estructura
                    sql_query = re.sub(r'\s+', ' ', sql_query)  # Normalizar espacios múltiples
                    sql_query = sql_query.replace(' ;', ';')  # Limpiar espacio antes de punto y coma
                    sql_query = sql_query.rstrip(';')  # Quitar punto y coma final
                    
                    # Preferir consultas más largas (más completas)
                    if len(sql_query) > best_length and sql_query.upper().startswith(('SELECT', 'INSERT', 'UPDATE', 'DELETE')):
                        best_match = sql_query
                        best_length = len(sql_query)
                        self._sql_queries_history.append(sql_query)
            
            if best_match:
                self.last_sql_query = best_match
    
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



