from datetime import datetime
from db import conectar_db

def procesar_venta(items):
    """
    Procesa una venta completa de manera atómica.
    
    Args:
        items: Lista de tuplas (producto_id, cantidad)
        
    Returns:
        dict: {
            'success': bool,
            'message': str,
            'data': dict (opcional, con 'venta_id', 'total', 'fecha', 'detalles')
        }
    """
    if not items:
        return {'success': False, 'message': "No hay productos para vender."}
    
    conn = conectar_db()
    cursor = conn.cursor()
    
    try:
        fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        total = 0
        detalles_venta = []
        
        # 1. Validar stock y calcular total
        for prod_id, cantidad in items:
            cursor.execute('SELECT nombre, precio, stock FROM productos WHERE id = ?', (prod_id,))
            producto = cursor.fetchone()
            
            if not producto:
                return {'success': False, 'message': f"Producto ID {prod_id} no encontrado."}
            
            nombre, precio, stock = producto
            
            if stock < cantidad:
                return {
                    'success': False, 
                    'message': f"Stock insuficiente para '{nombre}'. Disponible: {stock}, Solicitado: {cantidad}"
                }
            
            subtotal = precio * cantidad
            total += subtotal
            detalles_venta.append({
                'producto_id': prod_id,
                'nombre': nombre,
                'precio': precio,
                'cantidad': cantidad,
                'subtotal': subtotal
            })
        
        # 2. Insertar venta
        cursor.execute('INSERT INTO ventas (fecha, total) VALUES (?, ?)', (fecha, total))
        venta_id = cursor.lastrowid
        
        # 3. Insertar detalles y actualizar stock
        for detalle in detalles_venta:
            cursor.execute(
                'INSERT INTO detalles_ventas (venta_id, producto_id, cantidad) VALUES (?, ?, ?)',
                (venta_id, detalle['producto_id'], detalle['cantidad'])
            )
            
            cursor.execute(
                'UPDATE productos SET stock = stock - ? WHERE id = ?',
                (detalle['cantidad'], detalle['producto_id'])
            )
        
        conn.commit()
        
        return {
            'success': True,
            'message': "Venta registrada exitosamente.",
            'data': {
                'venta_id': venta_id,
                'fecha': fecha,
                'total': total,
                'detalles': detalles_venta
            }
        }
        
    except Exception as e:
        conn.rollback()
        return {'success': False, 'message': f"Error inesperado: {str(e)}"}
    finally:
        conn.close()
