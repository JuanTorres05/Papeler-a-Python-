from utils import login, ver_reportes, registrar_usuario
from inventario import agregar_producto, ver_inventario, editar_producto, eliminar_producto, buscar_producto
from ventas import registrar_venta
from internet import iniciar_sesion, finalizar_sesion, ver_sesiones_activas
from db import crear_tablas

crear_tablas()  # Asegura tablas

def menu():
    """Menú principal del sistema de papelería."""
    if not login():
        return  # Sale si login falla
    
    while True:
        print("\n" + "="*60)
        print("📋 MENÚ PRINCIPAL - SISTEMA DE PAPELERÍA")
        print("="*60)
        print("1.  Agregar producto")
        print("2.  Ver inventario")
        print("3.  Buscar producto")
        print("4.  Editar producto")
        print("5.  Eliminar producto")
        print("6.  Registrar venta")
        print("7.  Iniciar sesión internet")
        print("8.  Finalizar sesión internet")
        print("9.  Ver sesiones activas")
        print("10. Ver reportes")
        print("11. Registrar nuevo usuario")
        print("12. Salir")
        print("="*60)
        
        opcion = input("Elige opción: ").strip()
        
        try:
            if opcion == '1':
                print("\n--- Agregar Producto ---")
                nombre = input("Nombre: ").strip()
                if not nombre:
                    print("✗ El nombre no puede estar vacío.")
                    continue
                
                try:
                    precio = float(input("Precio: "))
                    stock = int(input("Stock inicial: "))
                    agregar_producto(nombre, precio, stock)
                except ValueError:
                    print("✗ Error: Precio y stock deben ser números válidos.")
            
            elif opcion == '2':
                ver_inventario()
            
            elif opcion == '3':
                print("\n--- Buscar Producto ---")
                termino = input("Término de búsqueda: ").strip()
                if termino:
                    buscar_producto(termino)
                else:
                    print("✗ Debes ingresar un término de búsqueda.")
            
            elif opcion == '4':
                print("\n--- Editar Producto ---")
                try:
                    producto_id = int(input("ID producto: "))
                    
                    # CORRECCIÓN CRÍTICA: Ahora maneja correctamente los inputs
                    nombre_input = input("Nuevo nombre (enter para no cambiar): ").strip()
                    nombre = nombre_input if nombre_input else None
                    
                    precio_input = input("Nuevo precio (enter para no cambiar): ").strip()
                    precio = float(precio_input) if precio_input else None
                    
                    stock_input = input("Nuevo stock (enter para no cambiar): ").strip()
                    stock = int(stock_input) if stock_input else None
                    
                    editar_producto(producto_id, nombre, precio, stock)
                except ValueError:
                    print("✗ Error: ID, precio y stock deben ser números válidos.")
            
            elif opcion == '5':
                print("\n--- Eliminar Producto ---")
                try:
                    producto_id = int(input("ID producto: "))
                    confirmacion = input(f"¿Estás seguro de eliminar el producto {producto_id}? (s/n): ").strip().lower()
                    if confirmacion == 's':
                        eliminar_producto(producto_id)
                    else:
                        print("Eliminación cancelada.")
                except ValueError:
                    print("✗ Error: El ID debe ser un número válido.")
            
            elif opcion == '6':
                registrar_venta()
            
            elif opcion == '7':
                print("\n--- Iniciar Sesión Internet ---")
                estacion = input("Estación (ej. PC1): ").strip()
                if estacion:
                    iniciar_sesion(estacion)
                else:
                    print("✗ El nombre de la estación no puede estar vacío.")
            
            elif opcion == '8':
                print("\n--- Finalizar Sesión Internet ---")
                try:
                    sesion_id = int(input("ID sesión: "))
                    finalizar_sesion(sesion_id)
                except ValueError:
                    print("✗ Error: El ID de sesión debe ser un número válido.")
            
            elif opcion == '9':
                ver_sesiones_activas()
            
            elif opcion == '10':
                ver_reportes()
            
            elif opcion == '11':
                print("\n--- Registrar Nuevo Usuario ---")
                username = input("Nombre de usuario: ").strip()
                if not username:
                    print("✗ El nombre de usuario no puede estar vacío.")
                    continue
                
                password = input("Contraseña: ").strip()
                if not password:
                    print("✗ La contraseña no puede estar vacía.")
                    continue
                
                password_confirm = input("Confirmar contraseña: ").strip()
                if password != password_confirm:
                    print("✗ Las contraseñas no coinciden.")
                    continue
                
                registrar_usuario(username, password)
            
            elif opcion == '12':
                print("\n¡Hasta luego! 👋")
                break
            
            else:
                print("✗ Opción inválida. Por favor elige una opción del 1 al 12.")
        
        except KeyboardInterrupt:
            print("\n\n¡Hasta luego! 👋")
            break
        except Exception as e:
            print(f"✗ Error inesperado: {e}")

if __name__ == "__main__":
    menu()