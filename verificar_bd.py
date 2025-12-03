import sys
sys.path.insert(0, '.')
from db import conectar_db

# Verificar qué hay en la base de datos
conn = conectar_db()
cursor = conn.cursor()

# Contar productos
cursor.execute('SELECT COUNT(*) FROM productos')
count = cursor.fetchone()[0]
print(f"Total de productos en BD: {count}")

if count > 0:
    cursor.execute('SELECT id, nombre, precio, stock FROM productos LIMIT 5')
    productos = cursor.fetchall()
    print("\nPrimeros 5 productos:")
    for p in productos:
        print(f"  ID: {p[0]}, Nombre: {p[1]}, Precio: ${p[2]}, Stock: {p[3]}")
else:
    print("¡La base de datos está vacía!")

# Verificar ubicación de la base de datos
import os
db_path = os.path.abspath('papeleria.db')
print(f"\nUbicación de la BD: {db_path}")
print(f"¿Existe el archivo?: {os.path.exists(db_path)}")

conn.close()
