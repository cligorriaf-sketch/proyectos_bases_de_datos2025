# INSTRUCCIONES_INSTALACION.md
# 🚀 Guía de Instalación Paso a Paso

## 📋 Checklist de Instalación

### ✅ Paso 1: Instalar Dependencias
```bash
pip install -r requirements.txt
```

### ✅ Paso 2: Configurar MySQL
1. **Abrir MySQL Workbench**
2. **Ejecutar el script `sql/setup_database.sql`**:
   - Abre el archivo `sql/setup_database.sql`
   - Copia todo el contenido
   - Pégalo en MySQL Workbench
   - Ejecuta el script (Ctrl+Shift+Enter)

### ✅ Paso 3: Configurar Variables de Entorno
Edita tu archivo `.env` con tus datos reales:

```env
# Configuración de Base de Datos MySQL
DB_HOST=localhost
DB_PORT=3306
DB_NAME=mi_base_datos
DB_USER=root
DB_PASSWORD=TU_PASSWORD_REAL

# Configuración de Groq API
GROQ_API_KEY=TU_API_KEY_REAL_DE_GROQ

# Configuración del Modelo (opcional)
GROQ_MODEL=llama-3.3-70b-versatile
GROQ_TEMPERATURE=0
GROQ_MAX_TOKENS=1024
```

### ✅ Paso 4: Probar la Configuración
```bash
python test_connection.py
```

### ✅ Paso 5: Ejecutar el Agente
```bash
python main.py
```

## 🔧 Solución de Problemas Comunes

### ❌ Error: "ModuleNotFoundError"
**Solución:**
```bash
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

### ❌ Error: "Access denied for user"
**Solución:**
- Verifica usuario y contraseña en `.env`
- Confirma que el usuario tenga permisos en la base de datos

### ❌ Error: "Unknown database"
**Solución:**
- Ejecuta `sql/setup_database.sql` en MySQL Workbench
- Verifica el nombre de la base de datos en `.env`

### ❌ Error: "Invalid API key"
**Solución:**
- Obtén una nueva API key en [console.groq.com](https://console.groq.com)
- Actualiza `GROQ_API_KEY` en `.env`

## 📞 Comandos Útiles

### Verificar conexión MySQL:
```bash
mysql -u root -p -h localhost
```

### Verificar variables de entorno:
```bash
python -c "from dotenv import load_dotenv; import os; load_dotenv(); print('DB_HOST:', os.getenv('DB_HOST'))"
```

### Limpiar caché Python:
```bash
python -c "import sys; print(sys.path)"
```

## 🎯 Próximos Pasos Después de la Instalación

1. **Ejecuta el script de prueba**: `python test_connection.py`
2. **Si todo está bien, ejecuta**: `python main.py`
3. **Prueba con estas consultas**:
   - "¿Cuántos usuarios hay?"
   - "Muéstrame los productos más caros"
   - "¿Cuál es el promedio de salarios?"

## 📚 Recursos Adicionales

- [Documentación de Groq](https://console.groq.com/docs)
- [Documentación de LangChain](https://python.langchain.com/)
- [MySQL Workbench Manual](https://dev.mysql.com/doc/workbench/en/)

## 🆘 ¿Necesitas Ayuda?

Si tienes problemas:
1. Ejecuta `python test_connection.py` para diagnóstico
2. Revisa los mensajes de error específicos
3. Verifica que todos los pasos estén completados
4. Asegúrate de que MySQL esté ejecutándose




