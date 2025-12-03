import sys
sys.path.insert(0, '.')
from db import conectar_db

# Agregar productos de ejemplo
conn = conectar_db()
cursor = conn.cursor()

productos_ejemplo = [
    ('Lapicero Azul', 1.50, 100),
    ('Cuaderno 100 hojas', 5.00, 50),
    ('Borrador', 0.50, 200),
    ('Regla 30cm', 2.00, 75),
    ('Tijeras', 3.50, 30),
    ('Pegamento', 2.50, 60),
    ('Marcador Negro', 1.80, 80),
    ('Folder Manila', 0.75, 150),
    ('Resma Papel A4', 12.00, 25),
    ('Corrector Liquido', 2.20, 40),
]

print("Agregando productos de ejemplo...")
for nombre, precio, stock in productos_ejemplo:
    try:
        cursor.execute('INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)', 
                      (nombre, precio, stock))
        print(f"  + {nombre}")
    except Exception as e:
        print(f"  x {nombre} (ya existe)")

conn.commit()
conn.close()

print("\nProductos agregados exitosamente!")
print("Ahora puedes usar el sistema de ventas e inventario.")
