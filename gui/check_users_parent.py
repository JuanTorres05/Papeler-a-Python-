import sys
import os
import sqlite3

# Intentar conectar a la DB en el directorio padre
db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'papeleria.db'))
print(f"Buscando DB en: {db_path}")

if os.path.exists(db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT username FROM usuarios")
        users = cursor.fetchall()
        print("Usuarios encontrados:", users)
        conn.close()
    except Exception as e:
        print(f"Error al leer DB: {e}")
else:
    print("No se encontró el archivo de base de datos en el directorio padre.")
