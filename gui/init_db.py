"""
Script de inicialización de la base de datos del sistema de papelería
Crea todas las tablas necesarias y un usuario administrador por defecto
"""
import sys
import os
import secrets

# Add parent directory to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from db import conectar_db
from utils import hash_password

def init_database():
    """Inicializa la base de datos con todas las tablas necesarias"""
    print("Inicializando base de datos...")
    
    try:
        conn = conectar_db()
        cursor = conn.cursor()
        
        # Tabla de usuarios
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                salt TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de productos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                precio REAL NOT NULL,
                stock INTEGER NOT NULL DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de ventas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                total REAL NOT NULL,
                fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabla de detalle de ventas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS detalle_ventas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                venta_id INTEGER NOT NULL,
                producto_id INTEGER NOT NULL,
                cantidad INTEGER NOT NULL,
                precio_unitario REAL NOT NULL,
                subtotal REAL NOT NULL,
                FOREIGN KEY (venta_id) REFERENCES ventas(id),
                FOREIGN KEY (producto_id) REFERENCES productos(id)
            )
        ''')
        
        # Tabla de sesiones de internet
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sesiones_internet (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cliente TEXT NOT NULL,
                hora_inicio TIMESTAMP NOT NULL,
                hora_fin TIMESTAMP,
                duracion_minutos INTEGER,
                costo REAL,
                pagado INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        print("✓ Tablas creadas exitosamente")
        
        # Crear usuario administrador por defecto
        create_admin_user(cursor, conn)
        
        # Crear algunos productos de ejemplo
        create_sample_products(cursor, conn)
        
        conn.close()
        print("\n✓ Base de datos inicializada correctamente")
        
    except Exception as e:
        print(f"✗ Error al inicializar la base de datos: {e}")

def create_admin_user(cursor, conn):
    """Crea el usuario administrador por defecto"""
    try:
        username = "admin"
        password = "admin123"
        
        # Verificar si ya existe
        cursor.execute("SELECT id FROM usuarios WHERE username = ?", (username,))
        if cursor.fetchone():
            print(f"✓ Usuario '{username}' ya existe")
            return
        
        # Crear salt y hash
        salt = secrets.token_hex(16)
        hashed_password = hash_password(password, salt)
        
        cursor.execute(
            "INSERT INTO usuarios (username, password, salt) VALUES (?, ?, ?)",
            (username, hashed_password, salt)
        )
        
        conn.commit()
        print(f"\n✓ Usuario administrador creado:")
        print(f"  Usuario: {username}")
        print(f"  Contraseña: {password}")
        
    except Exception as e:
        print(f"✗ Error al crear usuario administrador: {e}")

def create_sample_products(cursor, conn):
    """Crea productos de muestra"""
    try:
        # Verificar si ya hay productos
        cursor.execute("SELECT COUNT(*) FROM productos")
        count = cursor.fetchone()[0]
        
        if count > 0:
            print(f"✓ Ya existen {count} productos en la base de datos")
            return
        
        # Productos comunes en una papelería colombiana
        productos_muestra = [
            ("Cuaderno 100 hojas", 3500, 50),
            ("Lapicero BIC azul", 800, 100),
            ("Lapicero BIC negro", 800, 100),
            ("Lápiz Mirado #2", 500, 80),
            ("Borrador blanco", 300, 60),
            ("Tijeras escolares", 2500, 30),
            ("Pegante en barra", 1500, 40),
            ("Resma papel carta", 12000, 20),
            ("Corrector líquido", 2000, 45),
            ("Marcadores x12", 8000, 25),
        ]
        
        cursor.executemany(
            "INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)",
            productos_muestra
        )
        
        conn.commit()
        print(f"\n✓ Se crearon {len(productos_muestra)} productos de ejemplo")
        
    except Exception as e:
        print(f"✗ Error al crear productos de muestra: {e}")

if __name__ == "__main__":
    init_database()
