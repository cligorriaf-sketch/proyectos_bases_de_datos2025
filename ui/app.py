import os
import sys
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv

# Asegurar que el directorio raíz del proyecto esté en PYTHONPATH
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Cargar variables de entorno
load_dotenv()

st.set_page_config(page_title="Agente de Base de Datos", page_icon="🤖", layout="centered")

st.title("🤖 Agente de Base de Datos (Groq + LangChain)")
st.caption("Consulta tu base de datos en lenguaje natural")

@st.cache_resource(show_spinner=False)
def get_agent():
    from agent.groq_sql_agent_working import create_groq_sql_agent
    return create_groq_sql_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("⚙️ Configuración")
    db_name = os.getenv("DB_NAME", "mi_base_datos")
    model_name = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")
    st.write(f"Base de datos: `{db_name}`")
    st.write(f"Modelo: `{model_name}`")
    if st.button("Limpiar conversación"):
        st.session_state.messages = []
        st.experimental_rerun()

# Historial de chat
for role, content in st.session_state.messages:
    with st.chat_message("user" if role == "user" else "assistant"):
        st.markdown(content)

prompt = st.chat_input("Escribe tu pregunta sobre la base de datos…")

if prompt:
    # Mostrar mensaje del usuario
    st.session_state.messages.append(("user", prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Procesando consulta…"):
            try:
                agent = get_agent()
                respuesta = agent.run(prompt)
                sql_query = agent.get_last_sql_query() if hasattr(agent, 'get_last_sql_query') else None
                
                # Agregar la consulta SQL a la respuesta si está disponible
                if sql_query:
                    respuesta_completa = f"**🔍 Consulta SQL ejecutada:**\n\n```sql\n{sql_query}\n```\n\n---\n\n**Respuesta:**\n\n{respuesta}"
                else:
                    respuesta_completa = f"**⚠️ No se pudo capturar la consulta SQL**\n\n---\n\n**Respuesta:**\n\n{respuesta}"
                
            except Exception as e:
                respuesta_completa = f"⚠️ Error al procesar la consulta: {e}"
            st.markdown(respuesta_completa)
    st.session_state.messages.append(("assistant", respuesta_completa))


