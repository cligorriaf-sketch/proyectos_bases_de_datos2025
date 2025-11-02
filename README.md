# README.md
# 🤖 Agente de Base de Datos con Groq + LangChain

Este proyecto implementa un agente inteligente que puede responder preguntas sobre bases de datos MySQL usando lenguaje natural, impulsado por Groq y LangChain.

## 🚀 Características

- **Interfaz conversacional**: Haz preguntas en lenguaje natural
- **Integración con MySQL**: Conecta directamente con MySQL Workbench
- **Modelo Groq**: Utiliza modelos LLM de alta velocidad
- **Manejo de errores robusto**: Mensajes claros y diagnósticos útiles
- **Configuración segura**: Variables de entorno para credenciales

## 📋 Requisitos Previos

1. **Python 3.8+**
2. **MySQL Server** (con MySQL Workbench)
3. **API Key de Groq** (gratuita en [console.groq.com](https://console.groq.com))

## 🛠️ Instalación

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Configurar variables de entorno
Crea un archivo `.env` en la raíz del proyecto:

```env
# Configuración de Base de Datos MySQL
DB_HOST=localhost
DB_PORT=3306
DB_NAME=mi_base_datos
DB_USER=root
DB_PASSWORD=tu_password_mysql

# Configuración de Groq API
GROQ_API_KEY=tu_api_key_groq_aqui

# Configuración del Modelo (opcional)
GROQ_MODEL=mixtral-8x7b-32768
GROQ_TEMPERATURE=0
GROQ_MAX_TOKENS=1024
```

### 3. Configurar base de datos MySQL
1. Abre MySQL Workbench
2. Ejecuta el script `sql/setup_database.sql` para crear la base de datos y datos de ejemplo
3. Verifica que la conexión funcione con tus credenciales

## 🎯 Uso

### Ejecutar el agente
```bash
python main.py
```

### Interfaz web (Streamlit)
```bash
pip install -r requirements.txt
streamlit run ui/app.py
```
Luego abre el enlace que muestra Streamlit (por defecto `http://localhost:8501`).

### Interfaz de escritorio (sin servidor)

**Opción 1: Usar archivo .bat (más fácil)**
Simplemente haz doble clic en:
- `iniciar_agente.bat` o `run_desktop_app.bat`

**Opción 2: Desde terminal**
```bash
python ui/desktop.py
```

Requiere que tengas configurado el `.env` y acceso a la base de datos.

### Ejemplos de consultas
- "¿Cuántos usuarios hay en la tabla usuarios?"
- "Muéstrame los primeros 10 productos más caros"
- "¿Cuál es el promedio de ventas por mes?"
- "Lista todos los empleados del departamento de ventas"
- "¿Qué productos se vendieron más este año?"
- "Muéstrame la estructura de las tablas"

### Comandos especiales
- `ayuda` - Muestra ejemplos de consultas
- `salir` / `exit` / `quit` - Termina el programa

## 📁 Estructura del Proyecto

```
proyecto final bases de datos/
├── main.py                    # Punto de entrada principal
├── agent/                     # Lógica del agente
│   └── groq_sql_agent_working.py
├── config/                    # Configuraciones
│   └── database_config.py
├── llm/                       # Configuración del modelo LLM
│   └── groq_model_config.py
├── tools/                     # Herramientas auxiliares
│   └── query_tool.py
├── sql/                       # Scripts SQL
│   ├── setup_database.sql
│   ├── mi_base_datos.sql
│   └── proyectofina_tienda_computadoras.sql
├── requirements.txt           # Dependencias Python
└── .env                       # Variables de entorno (crear manualmente)
```

## 🔧 Configuración Avanzada

### Modelos Groq disponibles
- `llama-3.3-70b-versatile` (recomendado)
- `llama-3.1-70b-versatile`
- `mixtral-8x7b-32768` (deprecated)

### Parámetros del modelo
- `GROQ_TEMPERATURE`: Controla la creatividad (0-1)
- `GROQ_MAX_TOKENS`: Máximo de tokens en la respuesta

## 🐛 Solución de Problemas

### Error de conexión MySQL
- Verifica que MySQL esté ejecutándose
- Confirma las credenciales en `.env`
- Asegúrate de que la base de datos exista

### Error de API Groq
- Verifica que `GROQ_API_KEY` esté configurada
- Confirma que la API key sea válida
- Verifica tu conexión a internet

### Error de dependencias
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

## 📝 Notas

- El agente utiliza el modelo `ZERO_SHOT_REACT_DESCRIPTION` de LangChain
- Las consultas se procesan en tiempo real
- Los errores se manejan de forma elegante con mensajes informativos

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Por favor:
1. Fork el proyecto
2. Crea una rama para tu feature
3. Commit tus cambios
4. Push a la rama
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.




