# llm/groq_model_config.py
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
Error de API Key de Groq:
   • Verifica que GROQ_API_KEY esté configurada en .env
   • Confirma que la API key sea válida
   • Obtén una nueva API key en console.groq.com
        """
    
    elif "rate limit" in error_msg:
        return """
Límite de velocidad excedido:
   • Has excedido el límite de requests por minuto
   • Espera unos minutos antes de intentar nuevamente
   • Considera usar un modelo diferente
        """
    
    elif "model" in error_msg and "not found" in error_msg:
        return """
Modelo no encontrado:
   • El modelo especificado no está disponible
   • Verifica GROQ_MODEL en .env
   • Modelos recomendados: llama-3.3-70b-versatile, llama-3.1-70b-versatile
        """
    
    elif "network" in error_msg or "connection" in error_msg:
        return """
Error de conexión a Groq:
   • Verifica tu conexión a internet
   • Groq puede estar experimentando problemas
   • Intenta nuevamente en unos minutos
        """
    
    else:
        return f"Error de Groq: {error}"

def get_groq_model():
    """
    Crea un modelo LLM de Groq compatible con LangChain.
    """
    try:
        # Obtener configuración desde variables de entorno
        api_key = os.getenv("GROQ_API_KEY")
        model = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
        temperature = float(os.getenv("GROQ_TEMPERATURE", "0"))
        max_tokens = int(os.getenv("GROQ_MAX_TOKENS", "1024"))
        
        if not api_key:
            raise ValueError("GROQ_API_KEY no está configurada en el archivo .env")
        
        print(f"Inicializando modelo Groq: {model}")
        
        llm = ChatGroq(
            groq_api_key=api_key,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens
        )
        
        print("Modelo Groq configurado correctamente")
        return llm
        
    except Exception as e:
        print(format_groq_error(e))
        raise
