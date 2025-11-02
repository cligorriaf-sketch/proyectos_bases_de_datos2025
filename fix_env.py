# fix_env.py
"""
Script para corregir automáticamente el archivo .env
"""

import os
import re

def fix_env_file():
    """Corrige el archivo .env agregando DB_PORT si falta."""
    print("🔧 Corrigiendo archivo .env...")
    
    try:
        # Leer archivo .env actual
        if os.path.exists('.env'):
            with open('.env', 'r', encoding='utf-8') as f:
                content = f.read()
        else:
            print("❌ Archivo .env no encontrado")
            return False
        
        # Verificar si DB_PORT está presente
        if 'DB_PORT=' in content:
            print("✅ DB_PORT ya está presente en .env")
            return True
        
        # Agregar DB_PORT después de DB_HOST
        if 'DB_HOST=' in content:
            # Reemplazar DB_HOST=localhost por DB_HOST=localhost\nDB_PORT=3306
            content = re.sub(
                r'DB_HOST=([^\n]+)',
                r'DB_HOST=\1\nDB_PORT=3306',
                content
            )
            
            # Escribir archivo corregido
            with open('.env', 'w', encoding='utf-8') as f:
                f.write(content)
            
            print("✅ DB_PORT agregado al archivo .env")
            return True
        else:
            print("❌ No se encontró DB_HOST en el archivo .env")
            return False
            
    except Exception as e:
        print(f"❌ Error al corregir archivo .env: {e}")
        return False

def show_env_content():
    """Muestra el contenido actual del archivo .env"""
    print("\n📄 Contenido actual del archivo .env:")
    print("-" * 40)
    
    try:
        if os.path.exists('.env'):
            with open('.env', 'r', encoding='utf-8') as f:
                content = f.read()
            print(content)
        else:
            print("❌ Archivo .env no encontrado")
    except Exception as e:
        print(f"❌ Error al leer archivo .env: {e}")

if __name__ == "__main__":
    print("🚀 Corrigiendo archivo .env...")
    print("=" * 40)
    
    show_env_content()
    
    if fix_env_file():
        print("\n✅ Archivo .env corregido exitosamente")
        print("💡 Ahora ejecuta: python test_connection.py")
        
        print("\n📄 Contenido corregido del archivo .env:")
        print("-" * 40)
        show_env_content()
    else:
        print("\n❌ Error al corregir archivo .env")
        print("💡 Revisa los errores anteriores")



