import unittest
import sqlite3
import os
from services.ventas_service import procesar_venta
from db import crear_tablas, conectar_db

class TestVentasService(unittest.TestCase):
    def setUp(self):
        # Asegurar que las tablas existan
        crear_tablas()
        
        # Crear producto de prueba
        conn = conectar_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO productos (nombre, precio, stock) VALUES ('Test Product', 10.0, 100)")
        self.prod_id = cursor.lastrowid
        conn.commit()
        conn.close()

    def tearDown(self):
        # Limpiar datos de prueba
        conn = conectar_db()
        cursor = conn.cursor()
        # Primero eliminar las ventas asociadas (esto debería eliminar detalles por cascada si está configurado, 
        # pero para estar seguros eliminamos en orden)
        
        # Obtener IDs de ventas asociadas al producto
        cursor.execute("SELECT venta_id FROM detalles_ventas WHERE producto_id = ?", (self.prod_id,))
        ventas_ids = [row[0] for row in cursor.fetchall()]
        
        if ventas_ids:
            # Eliminar detalles
            cursor.execute("DELETE FROM detalles_ventas WHERE producto_id = ?", (self.prod_id,))
            # Eliminar ventas
            placeholders = ','.join('?' * len(ventas_ids))
            cursor.execute(f"DELETE FROM ventas WHERE id IN ({placeholders})", ventas_ids)
            
        # Finalmente eliminar el producto
        cursor.execute("DELETE FROM productos WHERE id = ?", (self.prod_id,))
        conn.commit()
        conn.close()

    def test_venta_exitosa(self):
        items = [(self.prod_id, 5)]
        resultado = procesar_venta(items)
        
        self.assertTrue(resultado['success'])
        self.assertIn('venta_id', resultado['data'])
        self.assertEqual(resultado['data']['total'], 50.0)
        
        # Verificar stock actualizado
        conn = conectar_db()
        cursor = conn.cursor()
        cursor.execute("SELECT stock FROM productos WHERE id = ?", (self.prod_id,))
        stock = cursor.fetchone()[0]
        conn.close()
        self.assertEqual(stock, 95)

    def test_stock_insuficiente(self):
        items = [(self.prod_id, 101)]
        resultado = procesar_venta(items)
        
        self.assertFalse(resultado['success'])
        self.assertIn('Stock insuficiente', resultado['message'])

    def test_producto_inexistente(self):
        items = [(999999, 1)]
        resultado = procesar_venta(items)
        
        self.assertFalse(resultado['success'])
        self.assertIn('no encontrado', resultado['message'])

if __name__ == '__main__':
    unittest.main()
