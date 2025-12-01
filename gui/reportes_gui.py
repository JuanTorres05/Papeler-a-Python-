"""
Módulo de Reportes GUI
"""
import tkinter as tk
from tkinter import ttk
from datetime import datetime
import sys
sys.path.append('..')
from gui.widgets import DataTable
from db import conectar_db

class ReportesModule(tk.Frame):
    """Módulo de visualización de reportes"""
    
    def __init__(self, parent):
        super().__init__(parent, bg="white")
        
        self.create_widgets()
        self.load_data()
    
    def create_widgets(self):
        """Crea los widgets del módulo"""
        # Título
        tk.Label(
            self,
            text="📊 Reportes y Estadísticas",
            font=("Segoe UI", 20, "bold"),
            bg="white"
        ).pack(pady=(0, 20))
        
        # Tabs
        notebook = ttk.Notebook(self)
        notebook.pack(fill='both', expand=True)
        
        # Tab: Resumen
        summary_tab = tk.Frame(notebook, bg="white")
        notebook.add(summary_tab, text="Resumen")
        self.create_summary_tab(summary_tab)
        
        # Tab: Inventario
        inventory_tab = tk.Frame(notebook, bg="white")
        notebook.add(inventory_tab, text="Inventario")
        self.create_inventory_tab(inventory_tab)
        
        # Tab: Ventas
        sales_tab = tk.Frame(notebook, bg="white")
        notebook.add(sales_tab, text="Ventas del Día")
        self.create_sales_tab(sales_tab)
        
        # Tab: Internet
        internet_tab = tk.Frame(notebook, bg="white")
        notebook.add(internet_tab, text="Internet")
        self.create_internet_tab(internet_tab)
    
    def create_summary_tab(self, parent):
        """Crea el tab de resumen"""
        # Frame de estadísticas
        stats_frame = tk.Frame(parent, bg="white")
        stats_frame.pack(fill='x', padx=40, pady=30)
        
        # Cards de estadísticas
        self.create_stat_card(stats_frame, "📦 Total Productos", "0", 0, 0)
        self.create_stat_card(stats_frame, "💰 Ventas Hoy", "$0.00", 0, 1)
        self.create_stat_card(stats_frame, "🌐 Sesiones Activas", "0", 1, 0)
        self.create_stat_card(stats_frame, "💵 Ingresos Internet", "$0.00", 1, 1)
        
        stats_frame.grid_columnconfigure(0, weight=1)
        stats_frame.grid_columnconfigure(1, weight=1)
    
    def create_stat_card(self, parent, title, value, row, col):
        """Crea una tarjeta de estadística"""
        card = tk.Frame(parent, bg="#f5f5f5", relief=tk.RAISED, borderwidth=1)
        card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        
        tk.Label(
            card,
            text=title,
            font=("Segoe UI", 12),
            bg="#f5f5f5",
            fg="#666"
        ).pack(pady=(20, 5))
        
        label = tk.Label(
            card,
            text=value,
            font=("Segoe UI", 24, "bold"),
            bg="#f5f5f5",
            fg="#2196F3"
        )
        label.pack(pady=(5, 20))
        
        # Guardar referencia para actualizar
        setattr(self, f"stat_{row}_{col}", label)
    
    def create_inventory_tab(self, parent):
        """Crea el tab de inventario"""
        columns = [
            ('nombre', 'Producto', 200),
            ('precio', 'Precio', 100),
            ('stock', 'Stock', 100),
            ('valor', 'Valor Total', 120)
        ]
        
        self.inventory_table = DataTable(parent, columns)
        self.inventory_table.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Total
        self.inventory_total_label = tk.Label(
            parent,
            text="Valor Total del Inventario: $0.00",
            font=("Segoe UI", 14, "bold"),
            bg="white",
            fg="#2196F3"
        )
        self.inventory_total_label.pack(pady=(0, 20))
    
    def create_sales_tab(self, parent):
        """Crea el tab de ventas"""
        columns = [
            ('id', 'ID', 60),
            ('fecha', 'Fecha', 200),
            ('total', 'Total', 120)
        ]
        
        self.sales_table = DataTable(parent, columns)
        self.sales_table.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Total
        self.sales_total_label = tk.Label(
            parent,
            text="Total Ventas del Día: $0.00",
            font=("Segoe UI", 14, "bold"),
            bg="white",
            fg="#4CAF50"
        )
        self.sales_total_label.pack(pady=(0, 20))
    
    def create_internet_tab(self, parent):
        """Crea el tab de internet"""
        columns = [
            ('estacion', 'Estación', 150),
            ('inicio', 'Inicio', 180),
            ('fin', 'Fin', 180),
            ('costo', 'Costo', 100)
        ]
        
        self.internet_table = DataTable(parent, columns)
        self.internet_table.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Total
        self.internet_total_label = tk.Label(
            parent,
            text="Total Ingresos Internet: $0.00",
            font=("Segoe UI", 14, "bold"),
            bg="white",
            fg="#FF9800"
        )
        self.internet_total_label.pack(pady=(0, 20))
    
    def load_data(self):
        """Carga todos los reportes"""
        try:
            conn = conectar_db()
            cursor = conn.cursor()
            
            # Estadísticas generales
            cursor.execute('SELECT COUNT(*) FROM productos')
            total_productos = cursor.fetchone()[0]
            
            hoy = datetime.now().strftime('%Y-%m-%d')
            cursor.execute('SELECT SUM(total) FROM ventas WHERE fecha LIKE ?', (f"{hoy}%",))
            ventas_hoy = cursor.fetchone()[0] or 0
            
            cursor.execute('SELECT COUNT(*) FROM sesiones_internet WHERE fin IS NULL')
            sesiones_activas = cursor.fetchone()[0]
            
            cursor.execute('SELECT SUM(costo) FROM sesiones_internet WHERE costo IS NOT NULL')
            ingresos_internet = cursor.fetchone()[0] or 0
            
            # Actualizar cards
            self.stat_0_0.config(text=str(total_productos))
            self.stat_0_1.config(text=f"${ventas_hoy:.2f}")
            self.stat_1_0.config(text=str(sesiones_activas))
            self.stat_1_1.config(text=f"${ingresos_internet:.2f}")
            
            # Inventario
            cursor.execute('SELECT nombre, precio, stock FROM productos ORDER BY nombre')
            productos = cursor.fetchall()
            inventory_data = []
            valor_total = 0
            for nombre, precio, stock in productos:
                valor = precio * stock
                valor_total += valor
                inventory_data.append((nombre, f"${precio:.2f}", stock, f"${valor:.2f}"))
            
            self.inventory_table.insert_data(inventory_data)
            self.inventory_total_label.config(text=f"Valor Total del Inventario: ${valor_total:.2f}")
            
            # Ventas del día
            cursor.execute('SELECT id, fecha, total FROM ventas WHERE fecha LIKE ? ORDER BY fecha DESC', (f"{hoy}%",))
            ventas = cursor.fetchall()
            sales_data = [(vid, fecha, f"${total:.2f}") for vid, fecha, total in ventas]
            self.sales_table.insert_data(sales_data)
            self.sales_total_label.config(text=f"Total Ventas del Día: ${ventas_hoy:.2f}")
            
            # Internet
            cursor.execute('SELECT estacion, inicio, fin, costo FROM sesiones_internet WHERE costo IS NOT NULL ORDER BY fin DESC LIMIT 20')
            sesiones = cursor.fetchall()
            internet_data = [(est, ini, fin, f"${costo:.2f}") for est, ini, fin, costo in sesiones]
            self.internet_table.insert_data(internet_data)
            self.internet_total_label.config(text=f"Total Ingresos Internet: ${ingresos_internet:.2f}")
            
            conn.close()
            
        except Exception as e:
            print(f"Error al cargar reportes: {e}")
