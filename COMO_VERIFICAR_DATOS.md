# 🔍 Cómo Verificar Datos en la Base de Datos

Después de modificar datos desde la interfaz, aquí tienes varias formas de verificarlos:

## 📋 Opción 1: Script de Verificación (Recomendado)

### Verificación Rápida
```bash
python verificar_datos.py
```
Muestra un resumen de todas las tablas con el conteo de registros.

### Modo Interactivo Completo
```bash
python verificar_datos.py --menu
```
Abre un menú interactivo donde puedes:
- Ver resumen de todas las tablas
- Ver datos detallados de una tabla específica
- Listar todas las tablas disponibles

**Ejemplo de uso:**
```
🔍 VERIFICADOR DE BASE DE DATOS
============================================================

Opciones:
  1. Ver resumen de todas las tablas
  2. Ver datos de una tabla específica
  3. Listar todas las tablas
  4. Salir

Selecciona una opción (1-4): 2

📊 TABLAS DISPONIBLES EN LA BASE DE DATOS:
============================================================
  1. usuarios
  2. productos
  3. empleados
  4. ventas

Ingresa el nombre de la tabla: usuarios

📋 DATOS DE LA TABLA: usuarios
================================================================================
  id                  | nombre              | email                     | ...
  --------------------------------------------------------------------------------
  1                   | Juan Pérez          | juan@email.com           | ...
  2                   | María García         | maria@email.com           | ...
```

---

## 🖥️ Opción 2: Desde la Interfaz Desktop

### Paso 1: Recargar Datos
1. Abre la aplicación desktop: `python ui/desktop.py`
2. Haz clic en el botón **"Gestionar Datos"** (verde)
3. Selecciona la tabla que modificaste
4. Haz clic en **"🔄 Recargar Datos"** para ver los cambios

### Paso 2: Verificar Cambios
Los cambios que hiciste (añadir, editar, eliminar) deberían aparecer inmediatamente después de recargar.

---

## 💻 Opción 3: MySQL Workbench (Visual)

1. **Abrir MySQL Workbench**
2. **Conectarte a tu servidor MySQL**
3. **Seleccionar tu base de datos** (ej: `mi_base_datos`)
4. **Ejecutar consultas SQL:**

```sql
-- Ver todos los registros de una tabla
SELECT * FROM usuarios;

-- Contar registros
SELECT COUNT(*) FROM usuarios;

-- Ver los últimos registros añadidos
SELECT * FROM usuarios ORDER BY id DESC LIMIT 10;

-- Verificar un registro específico
SELECT * FROM usuarios WHERE id = 1;
```

---

## 🖥️ Opción 4: Línea de Comandos MySQL

Abre la terminal y ejecuta:

```bash
mysql -u root -p
```

Luego ejecuta:

```sql
USE mi_base_datos;

-- Ver todas las tablas
SHOW TABLES;

-- Ver datos de una tabla
SELECT * FROM usuarios;

-- Contar registros
SELECT COUNT(*) FROM usuarios;
```

---

## 🧪 Opción 5: Script Python Personalizado

Puedes crear tu propio script para verificar cambios específicos:

```python
from tools.database_crud import get_table_data, get_all_tables
from tools.verify_database import show_table_data

# Ver todas las tablas
tables = get_all_tables()
print(f"Tablas disponibles: {tables}")

# Ver datos de una tabla específica
data, columns = get_table_data("usuarios")
print(f"\nTotal de usuarios: {len(data)}")
for row in data:
    print(row)
```

---

## ✅ Checklist de Verificación

Después de hacer cambios, verifica:

- [ ] **Los datos añadidos aparecen** en la lista
- [ ] **Los datos editados tienen los nuevos valores** correctos
- [ ] **Los datos eliminados ya no aparecen** en la lista
- [ ] **El conteo de registros es correcto** (usando `COUNT(*)`)
- [ ] **No hay errores** en la interfaz al recargar

---

## 🔧 Solución de Problemas

### Si no ves los cambios:

1. **Recarga los datos** en la interfaz (botón "🔄 Recargar Datos")
2. **Verifica que guardaste** los cambios correctamente
3. **Revisa la consola** por errores
4. **Verifica la conexión** a la base de datos

### Si hay errores:

```bash
# Verificar conexión
python test_connection.py

# Ver logs de errores en la consola
# Los errores aparecerán en la terminal donde ejecutaste la aplicación
```

---

## 📝 Ejemplo Práctico: Verificar un Cambio Específico

Supongamos que acabas de añadir un nuevo usuario:

```python
# verificar_usuario.py
from tools.database_crud import get_table_data
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

data, columns = get_table_data("usuarios")
print(f"\nTotal de usuarios: {len(data)}")
print("\nÚltimos 3 usuarios:")
for user in data[-3:]:
    print(f"  ID: {user.get('id')}, Nombre: {user.get('nombre')}, Email: {user.get('email')}")
```

Ejecuta:
```bash
python verificar_usuario.py
```

---

## 💡 Tips

- **Usa el modo interactivo** (`--menu`) para explorar todas las tablas fácilmente
- **Recarga siempre** después de hacer cambios para ver los resultados
- **Verifica desde MySQL Workbench** para una vista completa y profesional
- **Usa COUNT(*)** para verificar rápidamente si se añadieron/eliminaron registros



