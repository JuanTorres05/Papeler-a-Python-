import sys
sys.path.insert(0, '.')
from db import conectar_db
import hashlib
import os

# Generar salt y hash
salt = os.urandom(32).hex()
password = "admin123"
hashed = hashlib.sha256((password + salt).encode()).hexdigest()

# Insertar usuario
conn = conectar_db()
cursor = conn.cursor()
try:
    cursor.execute('INSERT INTO usuarios (username, password, salt) VALUES (?, ?, ?)', 
                  ('admin', hashed, salt))
    conn.commit()
    print("Usuario 'admin' creado exitosamente!")
except Exception as e:
    print(f"Error: {e}")
finally:
    conn.close()
