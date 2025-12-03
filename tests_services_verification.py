import unittest
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.inventario_service import agregar_producto, buscar_producto, eliminar_producto, obtener_inventario
from services.internet_service import iniciar_sesion, finalizar_sesion, obtener_sesiones_activas
from db import crear_tablas, conectar_db

class TestServices(unittest.TestCase):
    def setUp(self):
        # Ensure tables exist
        crear_tablas()
        
    def test_inventario_flow(self):
        print("\nTesting Inventory Flow...")
        # 1. Add Product
        try:
            agregar_producto("Test Product", 10.50, 100)
            print("[OK] Product added")
        except Exception as e:
            self.fail(f"Failed to add product: {e}")
            
        # 2. Search Product
        results = buscar_producto("Test Product")
        self.assertTrue(len(results) > 0)
        product_id = results[0][0]
        print(f"[OK] Product found (ID: {product_id})")
        
        # 3. Delete Product
        try:
            eliminar_producto(product_id)
            print("[OK] Product deleted")
        except Exception as e:
            self.fail(f"Failed to delete product: {e}")
            
    def test_internet_flow(self):
        print("\nTesting Internet Session Flow...")
        # 1. Start Session
        try:
            result = iniciar_sesion("PC-TEST")
            self.assertIsNotNone(result)
            session_id = result['id']
            print(f"[OK] Session started (ID: {session_id})")
        except Exception as e:
            self.fail(f"Failed to start session: {e}")
            
        # 2. Check Active Sessions
        active = obtener_sesiones_activas()
        self.assertTrue(any(s[0] == session_id for s in active))
        print("[OK] Session is active")
        
        # 3. End Session
        try:
            result = finalizar_sesion(session_id)
            self.assertIsNotNone(result)
            print(f"[OK] Session ended. Cost: ${result['costo']}")
        except Exception as e:
            self.fail(f"Failed to end session: {e}")

if __name__ == '__main__':
    unittest.main()
