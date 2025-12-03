import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

try:
    from db import conectar_db
    conn = conectar_db()
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM usuarios")
    users = cursor.fetchall()
    print("Usuarios encontrados:", users)
    
    # Si no hay usuarios, podríamos intentar crear uno por defecto o ver si hay un script de seed
    if not users:
        print("No hay usuarios registrados.")
        
    conn.close()
except Exception as e:
    print(f"Error al consultar DB: {e}")
