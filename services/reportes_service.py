from datetime import datetime, timedelta
from db import conectar_db

def obtener_resumen_stats():
    """Obtiene estadísticas generales para el dashboard."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        # Total Productos
        cursor.execute('SELECT COUNT(*) FROM productos')
        total_productos = cursor.fetchone()[0]
        
        # Ventas Hoy
        hoy = datetime.now().strftime('%Y-%m-%d')
        cursor.execute('SELECT SUM(total) FROM ventas WHERE fecha LIKE ?', (f"{hoy}%",))
        ventas_hoy = cursor.fetchone()[0] or 0.0
        
        # Ventas Mes Actual
        mes_actual = datetime.now().strftime('%Y-%m')
        cursor.execute('SELECT SUM(total) FROM ventas WHERE fecha LIKE ?', (f"{mes_actual}%",))
        ventas_mes = cursor.fetchone()[0] or 0.0
        
        # Sesiones Activas
        cursor.execute('SELECT COUNT(*) FROM sesiones_internet WHERE fin IS NULL')
        sesiones_activas = cursor.fetchone()[0]
        
        # Ingresos Internet Hoy
        cursor.execute('SELECT SUM(costo) FROM sesiones_internet WHERE costo IS NOT NULL AND (inicio LIKE ? OR fin LIKE ?)', (f"{hoy}%", f"{hoy}%"))
        ingresos_internet_hoy = cursor.fetchone()[0] or 0.0
        
        return {
            'total_productos': total_productos,
            'ventas_hoy': ventas_hoy,
            'ventas_mes': ventas_mes,
            'sesiones_activas': sesiones_activas,
            'ingresos_internet_hoy': ingresos_internet_hoy
        }
    except Exception as e:
        raise Exception(f"Error al obtener resumen: {e}")
    finally:
        conn.close()

def obtener_valor_inventario():
    """Obtiene el valor total del inventario y lista de productos."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT nombre, precio, stock FROM productos ORDER BY nombre')
        productos = cursor.fetchall()
        
        inventory_data = []
        valor_total = 0
        for nombre, precio, stock in productos:
            valor = precio * stock
            valor_total += valor
            inventory_data.append({
                'nombre': nombre,
                'precio': precio,
                'stock': stock,
                'valor_total': valor
            })
            
        return {
            'valor_total': valor_total,
            'productos': inventory_data
        }
    except Exception as e:
        raise Exception(f"Error al obtener inventario: {e}")
    finally:
        conn.close()

def obtener_ventas_dia(fecha=None):
    """Obtiene las ventas de una fecha específica (default hoy)."""
    if not fecha:
        fecha = datetime.now().strftime('%Y-%m-%d')
        
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT id, fecha, total FROM ventas WHERE fecha LIKE ? ORDER BY fecha DESC', (f"{fecha}%",))
        ventas = cursor.fetchall()
        
        ventas_data = []
        total_dia = 0
        for vid, f, t in ventas:
            total_dia += t
            ventas_data.append({
                'id': vid,
                'fecha': f,
                'total': t
            })
            
        return {
            'total_dia': total_dia,
            'ventas': ventas_data
        }
    except Exception as e:
        raise Exception(f"Error al obtener ventas: {e}")
    finally:
        conn.close()

def obtener_ingresos_internet(limit=50):
    """Obtiene historial de sesiones e ingresos totales."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT SUM(costo) FROM sesiones_internet WHERE costo IS NOT NULL')
        total_historico = cursor.fetchone()[0] or 0.0
        
        cursor.execute('SELECT estacion, inicio, fin, costo FROM sesiones_internet WHERE costo IS NOT NULL ORDER BY fin DESC LIMIT ?', (limit,))
        sesiones = cursor.fetchall()
        
        sesiones_data = []
        for est, ini, fin, costo in sesiones:
            sesiones_data.append({
                'estacion': est,
                'inicio': ini,
                'fin': fin,
                'costo': costo
            })
            
        return {
            'total_historico': total_historico,
            'sesiones': sesiones_data
        }
    except Exception as e:
        raise Exception(f"Error al obtener internet: {e}")
    finally:
        conn.close()
