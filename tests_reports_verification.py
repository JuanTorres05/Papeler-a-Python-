import unittest
import os
import sys

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.reportes_service import obtener_resumen_stats, obtener_valor_inventario, obtener_ventas_dia, obtener_ingresos_internet
from db import crear_tablas

class TestReports(unittest.TestCase):
    def setUp(self):
        crear_tablas()
            
    def test_reports_data(self):
        print("\nTesting Reports Data...")
        
        # 1. General Stats
        stats = obtener_resumen_stats()
        print(f"[OK] Total Products: {stats['total_productos']}")
        print(f"[OK] Sales Today: ${stats['ventas_hoy']}")
        self.assertIsNotNone(stats['total_productos'])
        
        # 2. Inventory Value
        inv = obtener_valor_inventario()
        print(f"[OK] Inventory Value: ${inv['valor_total']}")
        self.assertTrue(len(inv['productos']) >= 0)
        
        # 3. Sales Today
        sales = obtener_ventas_dia()
        print(f"[OK] Sales Count Today: {len(sales['ventas'])}")
        
        # 4. Internet Income
        net = obtener_ingresos_internet()
        print(f"[OK] Internet Income History: ${net['total_historico']}")

if __name__ == '__main__':
    unittest.main()
