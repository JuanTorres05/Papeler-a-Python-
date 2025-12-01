import sqlite3
import hashlib
import os
from tabulate import tabulate
from datetime import datetime
from db import conectar_db
from config import SALT_LENGTH

def generar_salt():
    """Genera un salt aleatorio para hashear contraseñas."""
    return os.urandom(SALT_LENGTH).hex()

def hash_password(password, salt):
    """Hashea la contraseña con salt para mayor seguridad."""
    return hashlib.sha256((password + salt).encode()).hexdigest()

def registrar_usuario(username, password):
    """Registra un nuevo usuario con contraseña hasheada y salt."""
    conn = conectar_db()
    cursor = conn.cursor()
    salt = generar_salt()
    hashed = hash_password(password, salt)
    try:
        cursor.execute('INSERT INTO usuarios (username, password, salt) VALUES (?, ?, ?)', 
                      (username, hashed, salt))
        conn.commit()
        print(f"✓ Usuario '{username}' registrado exitosamente.")
        return True
    except sqlite3.IntegrityError:
        print("✗ Error: El usuario ya existe.")
        return False
    except Exception as e:
        print(f"✗ Error al registrar usuario: {e}")
        return False
    finally:
        conn.close()

def login():
    """Sistema de login con validación mejorada."""
    try:
        username = input("Usuario: ").strip()
        password = input("Contraseña: ").strip()
        
        if not username or not password:
            print("✗ Usuario y contraseña no pueden estar vacíos.")
            return False
        
        conn = conectar_db()
        cursor = conn.cursor()
        cursor.execute('SELECT password, salt FROM usuarios WHERE username = ?', (username,))
        result = cursor.fetchone()
        conn.close()
        
        if result:
            stored_hash, salt = result
            hashed = hash_password(password, salt)
            if hashed == stored_hash:
                print("✓ Login exitoso.")
                return True
        
        print("✗ Credenciales incorrectas.")
        return False
    except Exception as e:
        print(f"✗ Error en login: {e}")
        return False

def ver_reportes():
    """Muestra reportes detallados con estadísticas."""
    try:
        conn = conectar_db()
        cursor = conn.cursor()
        
        # Reporte de inventario
        cursor.execute('SELECT * FROM productos ORDER BY nombre')
        productos = cursor.fetchall()
        print("\n" + "="*60)
        print("📦 INVENTARIO")
        print("="*60)
        if productos:
            print(tabulate(productos, headers=['ID', 'Nombre', 'Precio', 'Stock'], tablefmt='grid'))
            total_productos = len(productos)
            valor_total = sum(p[2] * p[3] for p in productos)
            print(f"\nTotal de productos: {total_productos}")
            print(f"Valor total del inventario: ${valor_total:.2f}")
        else:
            print("No hay productos en el inventario.")
        
        # Reporte de ventas hoy
        hoy = datetime.now().strftime('%Y-%m-%d')
        cursor.execute('SELECT * FROM ventas WHERE fecha LIKE ? ORDER BY fecha DESC', (f"{hoy}%",))
        ventas = cursor.fetchall()
        print("\n" + "="*60)
        print(f"💰 VENTAS DEL DÍA ({hoy})")
        print("="*60)
        if ventas:
            print(tabulate(ventas, headers=['ID', 'Fecha', 'Total'], tablefmt='grid'))
            total_ventas = sum(v[2] for v in ventas)
            print(f"\nTotal de ventas hoy: {len(ventas)}")
            print(f"Ingresos del día: ${total_ventas:.2f}")
        else:
            print("No hay ventas registradas hoy.")
        
        # Reporte de sesiones internet
        cursor.execute('SELECT * FROM sesiones_internet ORDER BY inicio DESC LIMIT 10')
        sesiones = cursor.fetchall()
        print("\n" + "="*60)
        print("🌐 SESIONES DE INTERNET (Últimas 10)")
        print("="*60)
        if sesiones:
            print(tabulate(sesiones, headers=['ID', 'Estación', 'Inicio', 'Fin', 'Costo'], tablefmt='grid'))
            sesiones_activas = sum(1 for s in sesiones if s[3] is None)
            total_ingresos = sum(s[4] for s in sesiones if s[4] is not None)
            print(f"\nSesiones activas: {sesiones_activas}")
            print(f"Ingresos por internet: ${total_ingresos:.2f}")
        else:
            print("No hay sesiones de internet registradas.")
        
        conn.close()
    except Exception as e:
        print(f"✗ Error al generar reportes: {e}")

# Para probar: Registra un usuario inicial
if __name__ == "__main__":
    registrar_usuario("admin", "admin123")  # Cambia la contraseña después