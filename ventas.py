from datetime import datetime
from inventario import ver_inventario
from tabulate import tabulate
from services.ventas_service import procesar_venta

def registrar_venta():
    """Registra una venta con múltiples productos usando el servicio centralizado."""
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
    
    # Procesar venta usando el servicio
    resultado = procesar_venta(productos_vendidos)
    
    if resultado['success']:
        data = resultado['data']
        detalles = data['detalles']
        
        # Generar recibo
        print("\n" + "="*60)
        print("✓ VENTA REGISTRADA EXITOSAMENTE")
        print("="*60)
        print(f"ID Venta: {data['venta_id']}")
        print(f"Fecha: {data['fecha']}")
        print("\nProductos:")
        
        # Preparar datos para tabulate (lista de listas/tuplas)
        tabla_detalles = [
            [d['nombre'], d['precio'], d['cantidad'], d['subtotal']]
            for d in detalles
        ]
        
        print(tabulate(tabla_detalles, 
                      headers=['Producto', 'Precio Unit.', 'Cantidad', 'Subtotal'], 
                      tablefmt='grid',
                      floatfmt='.2f'))
        print(f"\n{'TOTAL:':>40} ${data['total']:.2f}")
        print("="*60)
        return True
    else:
        print(f"\n✗ Error al registrar venta: {resultado['message']}")
        return False