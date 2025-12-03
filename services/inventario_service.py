from db import conectar_db
from config import STOCK_MINIMO_ALERTA

def agregar_producto(nombre, precio, stock):
    """Agrega un nuevo producto con validación."""
    if not nombre or not nombre.strip():
        raise ValueError("El nombre del producto no puede estar vacío.")
    
    if precio < 0 or stock < 0:
        raise ValueError("Precio y stock deben ser valores positivos.")
    
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)', 
                      (nombre.strip(), precio, stock))
        conn.commit()
        return True
    except Exception as e:
        raise Exception(f"Error al agregar producto: {e}")
    finally:
        conn.close()

def editar_producto(producto_id, nombre=None, precio=None, stock=None):
    """Edita un producto existente."""
    conn = conectar_db()
    cursor = conn.cursor()
    
    try:
        # Verificar que el producto existe
        cursor.execute('SELECT * FROM productos WHERE id = ?', (producto_id,))
        if not cursor.fetchone():
            raise ValueError(f"No existe un producto con ID {producto_id}.")
        
        updates = []
        params = []
        
        if nombre is not None:
            if not nombre.strip():
                raise ValueError("El nombre no puede estar vacío.")
            updates.append("nombre = ?")
            params.append(nombre.strip())
        
        if precio is not None:
            if precio < 0:
                raise ValueError("El precio no puede ser negativo.")
            updates.append("precio = ?")
            params.append(precio)
        
        if stock is not None:
            if stock < 0:
                raise ValueError("El stock no puede ser negativo.")
            updates.append("stock = ?")
            params.append(stock)
        
        if updates:
            params.append(producto_id)
            query = f"UPDATE productos SET {', '.join(updates)} WHERE id = ?"
            cursor.execute(query, params)
            conn.commit()
            return True
        else:
            return False
            
    except Exception as e:
        raise e
    finally:
        conn.close()

def eliminar_producto(producto_id):
    """Elimina un producto verificando integridad referencial."""
    conn = conectar_db()
    cursor = conn.cursor()
    
    try:
        # Verificar si el producto tiene ventas asociadas
        cursor.execute('SELECT COUNT(*) FROM detalles_ventas WHERE producto_id = ?', (producto_id,))
        ventas_count = cursor.fetchone()[0]
        
        if ventas_count > 0:
            raise ValueError(f"No se puede eliminar el producto porque tiene {ventas_count} venta(s) asociada(s). Sugerencia: Marcar stock en 0.")
        
        # Verificar que el producto existe
        cursor.execute('SELECT nombre FROM productos WHERE id = ?', (producto_id,))
        result = cursor.fetchone()
        if not result:
            raise ValueError(f"No existe un producto con ID {producto_id}.")
        
        cursor.execute('DELETE FROM productos WHERE id = ?', (producto_id,))
        conn.commit()
        return True
    except Exception as e:
        raise e
    finally:
        conn.close()

def buscar_producto(termino):
    """Busca productos por nombre."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT * FROM productos WHERE nombre LIKE ? ORDER BY nombre', 
                      (f'%{termino}%',))
        productos = cursor.fetchall()
        return productos
    except Exception as e:
        raise Exception(f"Error en búsqueda: {e}")
    finally:
        conn.close()

def obtener_inventario():
    """Obtiene todo el inventario."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT * FROM productos ORDER BY nombre')
        productos = cursor.fetchall()
        return productos
    except Exception as e:
        raise Exception(f"Error al obtener inventario: {e}")
    finally:
        conn.close()

def obtener_alertas_stock():
    """Obtiene productos con bajo stock."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT * FROM productos WHERE stock < ? ORDER BY stock ASC', (STOCK_MINIMO_ALERTA,))
        productos = cursor.fetchall()
        return productos
    except Exception as e:
        raise Exception(f"Error al obtener alertas: {e}")
    finally:
        conn.close()
