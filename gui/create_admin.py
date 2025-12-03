import sys
import os
import secrets

# Add parent dir to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from db import conectar_db
from utils import hash_password

def create_admin():
    try:
        conn = conectar_db()
        cursor = conn.cursor()
        
        username = "admin"
        password = "admin123"
        
        # Check if exists
        cursor.execute("SELECT * FROM usuarios WHERE username = ?", (username,))
        if cursor.fetchone():
            print(f"El usuario '{username}' ya existe.")
            return

        # Create salt and hash
        salt = secrets.token_hex(16)
        hashed_password = hash_password(password, salt)
        
        cursor.execute(
            "INSERT INTO usuarios (username, password, salt) VALUES (?, ?, ?)",
            (username, hashed_password, salt)
        )
        
        conn.commit()
        print(f"Usuario creado exitosamente.\nUsuario: {username}\nContraseña: {password}")
        conn.close()
        
    except Exception as e:
        print(f"Error al crear usuario: {e}")

if __name__ == "__main__":
    create_admin()
