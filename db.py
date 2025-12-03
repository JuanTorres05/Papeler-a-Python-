import sqlite3
import os
from config import DB_NAME

def conectar_db():
    """Conecta a la base de datos y devuelve la conexión."""
    # Asegurar ruta absoluta para evitar duplicados
    base_dir = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(base_dir, DB_NAME)
    
    conn = sqlite3.connect(db_path)
    conn.execute("PRAGMA foreign_keys = ON")  # Habilitar claves foráneas
    return conn

def crear_tablas():
    """Crea las tablas si no existen."""
    conn = conectar_db()
    cursor = conn.cursor()
    
    # Tabla productos
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL CHECK(precio >= 0),
            stock INTEGER NOT NULL CHECK(stock >= 0)
        )
    ''')
    
    # Tabla ventas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT NOT NULL,
            total REAL NOT NULL CHECK(total >= 0)
        )
    ''')
    
    # Tabla detalles_ventas (para items por venta)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS detalles_ventas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            venta_id INTEGER NOT NULL,
            producto_id INTEGER NOT NULL,
            cantidad INTEGER NOT NULL CHECK(cantidad > 0),
            FOREIGN KEY(venta_id) REFERENCES ventas(id) ON DELETE CASCADE,
            FOREIGN KEY(producto_id) REFERENCES productos(id) ON DELETE RESTRICT
        )
    ''')
    
    # Tabla sesiones_internet
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS sesiones_internet (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            estacion TEXT NOT NULL,
            inicio TEXT NOT NULL,
            fin TEXT,
            costo REAL CHECK(costo >= 0)
        )
    ''')
    
    # Tabla usuarios (para login) - con salt para seguridad mejorada
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            salt TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Tablas creadas o verificadas.")

# Ejecuta esto una vez para inicializar
if __name__ == "__main__":
    crear_tablas()