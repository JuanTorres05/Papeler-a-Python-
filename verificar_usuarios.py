import sys
sys.path.insert(0, '.')
from db import conectar_db
import hashlib
import os

# Listar usuarios existentes
conn = conectar_db()
cursor = conn.cursor()
cursor.execute('SELECT username FROM usuarios')
users = cursor.fetchall()

print("Usuarios en la base de datos:")
for user in users:
    print(f"  - {user[0]}")

# Crear usuario 'test' si no existe
salt = os.urandom(32).hex()
password = "test123"
hashed = hashlib.sha256((password + salt).encode()).hexdigest()

try:
    cursor.execute('INSERT INTO usuarios (username, password, salt) VALUES (?, ?, ?)', 
                  ('test', hashed, salt))
    conn.commit()
    print("\nUsuario 'test' creado!")
    print("  Usuario: test")
    print("  Password: test123")
except Exception as e:
    print(f"\nUsuario 'test' ya existe")

conn.close()
