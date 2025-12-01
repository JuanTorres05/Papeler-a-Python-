from datetime import datetime
from db import conectar_db
from inventario import actualizar_stock, ver_inventario
from tabulate import tabulate

def registrar_venta():
    """Registra una venta con múltiples productos usando transacciones atómicas."""
    productos_vendidos = []
    
    print("\n" + "="*60)
    print("💰 REGISTRAR NUEVA VENTA")
    print("="*60)
    
    while True:
        try:
            ver_inventario()  # Muestra inventario para elegir
            prod_id_input = input("\nID producto (0 para terminar): ").strip()
            
            if not prod_id_input:
                continue
            
            prod_id = int(prod_id_input)
            if prod_id == 0:
                break
            
            cant_input = input("Cantidad: ").strip()
            if not cant_input:
                print("✗ Cantidad no puede estar vacía.")
                continue
            
            cant = int(cant_input)
            if cant <= 0:
                print("✗ La cantidad debe ser mayor a 0.")
                continue
            
            productos_vendidos.append((prod_id, cant))
            print(f"✓ Agregado: Producto ID {prod_id}, Cantidad {cant}")
            
        except ValueError:
            print("✗ Error: Debes ingresar un número válido.")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    if not productos_vendidos:
        print("Venta cancelada - no se agregaron productos.")
        return False
    
    conn = conectar_db()
    cursor = conn.cursor()
    
    try:
        fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        total = 0
        detalles_venta = []
        
        # Verificar y calcular total
        for prod_id, cant in productos_vendidos:
            cursor.execute('SELECT nombre, precio, stock FROM productos WHERE id = ?', (prod_id,))
            result = cursor.fetchone()
            
            if not result:
                print(f"✗ Error: Producto con ID {prod_id} no existe.")
                conn.close()
                return False
            
            nombre, precio, stock = result
            
            if stock < cant:
                print(f"✗ Error: Stock insuficiente para '{nombre}'.")
                print(f"   Stock disponible: {stock}, solicitado: {cant}")
                conn.close()
                return False
            
            subtotal = precio * cant
            total += subtotal
            detalles_venta.append((nombre, precio, cant, subtotal))
        
        # Insertar venta (inicio de transacción atómica)
        cursor.execute('INSERT INTO ventas (fecha, total) VALUES (?, ?)', (fecha, total))
        venta_id = cursor.lastrowid
        
        # Insertar detalles y actualizar stock
        for i, (prod_id, cant) in enumerate(productos_vendidos):
            cursor.execute('INSERT INTO detalles_ventas (venta_id, producto_id, cantidad) VALUES (?, ?, ?)', 
                         (venta_id, prod_id, cant))
            
            # Actualizar stock directamente en la misma transacción
            cursor.execute('UPDATE productos SET stock = stock - ? WHERE id = ?', (cant, prod_id))
        
        # Commit de toda la transacción
        conn.commit()
        
        # Generar recibo
        print("\n" + "="*60)
        print("✓ VENTA REGISTRADA EXITOSAMENTE")
        print("="*60)
        print(f"ID Venta: {venta_id}")
        print(f"Fecha: {fecha}")
        print("\nProductos:")
        print(tabulate(detalles_venta, 
                      headers=['Producto', 'Precio Unit.', 'Cantidad', 'Subtotal'], 
                      tablefmt='grid',
                      floatfmt='.2f'))
        print(f"\n{'TOTAL:':>40} ${total:.2f}")
        print("="*60)
        
        return True
        
    except Exception as e:
        # Rollback en caso de error
        conn.rollback()
        print(f"✗ Error al registrar venta: {e}")
        print("   La transacción ha sido revertida.")
        return False
    finally:
        conn.close()