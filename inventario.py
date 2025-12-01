from db import conectar_db
from tabulate import tabulate
from config import STOCK_MINIMO_ALERTA

def agregar_producto(nombre, precio, stock):
    """Agrega un nuevo producto con validación."""
    if not nombre or not nombre.strip():
        print("✗ Error: El nombre del producto no puede estar vacío.")
        return False
    
    if precio < 0 or stock < 0:
        print("✗ Error: Precio y stock deben ser valores positivos.")
        return False
    
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('INSERT INTO productos (nombre, precio, stock) VALUES (?, ?, ?)', 
                      (nombre.strip(), precio, stock))
        conn.commit()
        print(f"✓ Producto '{nombre}' agregado exitosamente.")
        return True
    except Exception as e:
        print(f"✗ Error al agregar producto: {e}")
        return False
    finally:
        conn.close()

def editar_producto(producto_id, nombre=None, precio=None, stock=None):
    """Edita un producto existente. CORREGIDO: ahora acepta valores 0."""
    conn = conectar_db()
    cursor = conn.cursor()
    
    # Verificar que el producto existe
    cursor.execute('SELECT * FROM productos WHERE id = ?', (producto_id,))
    if not cursor.fetchone():
        print(f"✗ Error: No existe un producto con ID {producto_id}.")
        conn.close()
        return False
    
    updates = []
    params = []
    
    # CORRECCIÓN CRÍTICA: usar 'is not None' en lugar de validación booleana
    if nombre is not None:
        if not nombre.strip():
            print("✗ Error: El nombre no puede estar vacío.")
            conn.close()
            return False
        updates.append("nombre = ?")
        params.append(nombre.strip())
    
    if precio is not None:
        if precio < 0:
            print("✗ Error: El precio no puede ser negativo.")
            conn.close()
            return False
        updates.append("precio = ?")
        params.append(precio)
    
    if stock is not None:
        if stock < 0:
            print("✗ Error: El stock no puede ser negativo.")
            conn.close()
            return False
        updates.append("stock = ?")
        params.append(stock)
    
    if updates:
        try:
            params.append(producto_id)
            query = f"UPDATE productos SET {', '.join(updates)} WHERE id = ?"
            cursor.execute(query, params)
            conn.commit()
            print("✓ Producto actualizado exitosamente.")
            return True
        except Exception as e:
            print(f"✗ Error al actualizar producto: {e}")
            return False
        finally:
            conn.close()
    else:
        print("No se especificaron cambios.")
        conn.close()
        return False

def eliminar_producto(producto_id):
    """Elimina un producto verificando integridad referencial."""
    conn = conectar_db()
    cursor = conn.cursor()
    
    try:
        # Verificar si el producto tiene ventas asociadas
        cursor.execute('SELECT COUNT(*) FROM detalles_ventas WHERE producto_id = ?', (producto_id,))
        ventas_count = cursor.fetchone()[0]
        
        if ventas_count > 0:
            print(f"✗ Error: No se puede eliminar el producto porque tiene {ventas_count} venta(s) asociada(s).")
            print("   Sugerencia: Puedes marcar el stock en 0 en lugar de eliminarlo.")
            conn.close()
            return False
        
        # Verificar que el producto existe
        cursor.execute('SELECT nombre FROM productos WHERE id = ?', (producto_id,))
        result = cursor.fetchone()
        if not result:
            print(f"✗ Error: No existe un producto con ID {producto_id}.")
            conn.close()
            return False
        
        nombre = result[0]
        cursor.execute('DELETE FROM productos WHERE id = ?', (producto_id,))
        conn.commit()
        print(f"✓ Producto '{nombre}' eliminado exitosamente.")
        return True
    except Exception as e:
        print(f"✗ Error al eliminar producto: {e}")
        return False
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
        
        if productos:
            print(f"\n🔍 Resultados de búsqueda para '{termino}':")
            print(tabulate(productos, headers=['ID', 'Nombre', 'Precio', 'Stock'], tablefmt='grid'))
            return productos
        else:
            print(f"No se encontraron productos que coincidan con '{termino}'.")
            return []
    except Exception as e:
        print(f"✗ Error en búsqueda: {e}")
        return []
    finally:
        conn.close()

def ver_inventario():
    """Muestra el inventario y alerta bajo stock."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT * FROM productos ORDER BY nombre')
        productos = cursor.fetchall()
        
        if productos:
            print("\n" + "="*60)
            print("📦 INVENTARIO COMPLETO")
            print("="*60)
            print(tabulate(productos, headers=['ID', 'Nombre', 'Precio', 'Stock'], tablefmt='grid'))
            
            # Alertas de stock bajo
            productos_bajo_stock = [p for p in productos if p[3] < STOCK_MINIMO_ALERTA]
            if productos_bajo_stock:
                print(f"\n⚠️  ALERTAS DE STOCK BAJO (menos de {STOCK_MINIMO_ALERTA} unidades):")
                for prod in productos_bajo_stock:
                    print(f"   • '{prod[1]}' - Quedan solo {prod[3]} unidades")
        else:
            print("📦 Inventario vacío.")
    except Exception as e:
        print(f"✗ Error al mostrar inventario: {e}")
    finally:
        conn.close()

def actualizar_stock(producto_id, cantidad):
    """Actualiza stock (positivo para agregar, negativo para restar)."""
    conn = conectar_db()
    cursor = conn.cursor()
    try:
        cursor.execute('SELECT stock FROM productos WHERE id = ?', (producto_id,))
        result = cursor.fetchone()
        
        if not result:
            print(f"✗ Error: No existe un producto con ID {producto_id}.")
            return False
        
        current_stock = result[0]
        nuevo_stock = current_stock + cantidad
        
        if nuevo_stock < 0:
            print(f"✗ Error: Stock insuficiente. Stock actual: {current_stock}, intentando restar: {abs(cantidad)}")
            return False
        
        cursor.execute('UPDATE productos SET stock = stock + ? WHERE id = ?', (cantidad, producto_id))
        conn.commit()
        return True
    except Exception as e:
        print(f"✗ Error al actualizar stock: {e}")
        return False
    finally:
        conn.close()