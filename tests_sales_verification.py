import unittest
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.ventas_service import procesar_venta
from services.inventario_service import agregar_producto, buscar_producto
from db import crear_tablas

class TestSales(unittest.TestCase):
    def setUp(self):
        crear_tablas()
        # Ensure we have a product to sell
        try:
            agregar_producto("Sale Test Product", 20.00, 50)
        except:
            pass # Might already exist
            
    def test_sales_flow(self):
        print("\nTesting Sales Flow...")
        
        # 1. Find Product
        products = buscar_producto("Sale Test Product")
        self.assertTrue(len(products) > 0)
        prod_id = products[0][0]
        initial_stock = products[0][3]
        print(f"[OK] Found product ID: {prod_id}, Stock: {initial_stock}")
        
        # 2. Process Sale
        items = [(prod_id, 2)] # Sell 2 items
        result = procesar_venta(items)
        
        if result['success']:
            print(f"[OK] Sale processed. Total: ${result['data']['total']}")
            self.assertEqual(result['data']['total'], 40.00)
        else:
            self.fail(f"Sale failed: {result['message']}")
            
        # 3. Verify Stock Update
        products_after = buscar_producto("Sale Test Product")
        new_stock = products_after[0][3]
        print(f"[OK] New Stock: {new_stock}")
        self.assertEqual(new_stock, initial_stock - 2)

if __name__ == '__main__':
    unittest.main()
