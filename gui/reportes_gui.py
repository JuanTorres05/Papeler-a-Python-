"""
Módulo de Reportes GUI
"""
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('..')
from gui.widgets import DataTable, ModernButton, show_error
from gui.styles import COLORS, FONTS, PADDING
from services.reportes_service import obtener_resumen_stats, obtener_valor_inventario, obtener_ventas_dia, obtener_ingresos_internet

class ReportesModule(tk.Frame):
    """Módulo de visualización de reportes"""
    
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS['background'])
        
        self.create_widgets()
        self.load_data()
    
    def create_widgets(self):
        """Crea los widgets del módulo"""
        # Header
        header = tk.Frame(self, bg=COLORS['background'])
        header.pack(fill='x', pady=(0, PADDING['large']))
        
        tk.Label(
            header,
            text="📊 Reportes y Estadísticas",
            font=FONTS['subtitle'],
            bg=COLORS['background'],
            fg=COLORS['text_primary']
        ).pack(side='left')
        
        ModernButton(
            header,
            text="🔄 Actualizar Todo",
            command=self.load_data,
            type='ghost'
        ).pack(side='right')
        
        # Tabs
        notebook = ttk.Notebook(self)
        notebook.pack(fill='both', expand=True)
        
        # Tab: Resumen
        summary_tab = tk.Frame(notebook, bg=COLORS['surface'])
        notebook.add(summary_tab, text="Resumen General")
        self.create_summary_tab(summary_tab)
        
        # Tab: Inventario
        inventory_tab = tk.Frame(notebook, bg=COLORS['surface'])
        notebook.add(inventory_tab, text="Valor Inventario")
        self.create_inventory_tab(inventory_tab)
        
        # Tab: Ventas
        sales_tab = tk.Frame(notebook, bg=COLORS['surface'])
        notebook.add(sales_tab, text="Ventas del Día")
        self.create_sales_tab(sales_tab)
        
        # Tab: Internet
        internet_tab = tk.Frame(notebook, bg=COLORS['surface'])
        notebook.add(internet_tab, text="Ingresos Internet")
        self.create_internet_tab(internet_tab)
    
    def create_summary_tab(self, parent):
        """Crea el tab de resumen"""
        # Container
        container = tk.Frame(parent, bg=COLORS['surface'], padx=PADDING['large'], pady=PADDING['large'])
        container.pack(fill='both', expand=True)
        
        # Grid de tarjetas
        self.cards_frame = tk.Frame(container, bg=COLORS['surface'])
        self.cards_frame.pack(fill='x')
        
        # Definir tarjetas (referencias para actualizar)
        self.card_productos = self.create_stat_card(self.cards_frame, "📦 Productos", "0", 0, 0, COLORS['primary'])
        self.card_ventas_hoy = self.create_stat_card(self.cards_frame, "💰 Ventas Hoy", "$0.00", 0, 1, COLORS['success'])
        self.card_ventas_mes = self.create_stat_card(self.cards_frame, "📅 Ventas Mes", "$0.00", 0, 2, COLORS['info'])
        
        self.card_sesiones = self.create_stat_card(self.cards_frame, "🌐 Sesiones Activas", "0", 1, 0, COLORS['warning'])
        self.card_ingresos_net = self.create_stat_card(self.cards_frame, "💵 Internet Hoy", "$0.00", 1, 1, COLORS['accent'])
        
        self.cards_frame.grid_columnconfigure(0, weight=1)
        self.cards_frame.grid_columnconfigure(1, weight=1)
        self.cards_frame.grid_columnconfigure(2, weight=1)
    
    def create_stat_card(self, parent, title, value, row, col, color):
        """Crea una tarjeta de estadística estilizada"""
        card = tk.Frame(parent, bg="white", relief=tk.RIDGE, borderwidth=1)
        card.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
        
        # Borde superior de color
        tk.Frame(card, bg=color, height=4).pack(fill='x')
        
        tk.Label(
            card,
            text=title,
            font=FONTS['body'],
            bg="white",
            fg=COLORS['text_secondary']
        ).pack(pady=(15, 5))
        
        label = tk.Label(
            card,
            text=value,
            font=FONTS['title'],
            bg="white",
            fg=COLORS['text_primary']
        )
        label.pack(pady=(0, 15))
        
        return label
    
    def create_inventory_tab(self, parent):
        """Crea el tab de inventario"""
        # Total Header
        self.inventory_total_label = tk.Label(
            parent,
            text="Valor Total: $0.00",
            font=FONTS['subtitle'],
            bg=COLORS['surface'],
            fg=COLORS['primary']
        )
        self.inventory_total_label.pack(pady=PADDING['medium'])
        
        columns = [
            ('nombre', 'Producto', 250),
            ('precio', 'Precio', 100),
            ('stock', 'Stock', 100),
            ('valor', 'Valor Total', 120)
        ]
        
        self.inventory_table = DataTable(parent, columns)
        self.inventory_table.pack(fill='both', expand=True, padx=PADDING['medium'], pady=(0, PADDING['medium']))
    
    def create_sales_tab(self, parent):
        """Crea el tab de ventas"""
        self.sales_total_label = tk.Label(
            parent,
            text="Total Hoy: $0.00",
            font=FONTS['subtitle'],
            bg=COLORS['surface'],
            fg=COLORS['success']
        )
        self.sales_total_label.pack(pady=PADDING['medium'])
        
        columns = [
            ('id', 'ID Venta', 80),
            ('fecha', 'Hora', 200),
            ('total', 'Total', 120)
        ]
        
        self.sales_table = DataTable(parent, columns)
        self.sales_table.pack(fill='both', expand=True, padx=PADDING['medium'], pady=(0, PADDING['medium']))
    
    def create_internet_tab(self, parent):
        """Crea el tab de internet"""
        self.internet_total_label = tk.Label(
            parent,
            text="Ingresos Históricos: $0.00",
            font=FONTS['subtitle'],
            bg=COLORS['surface'],
            fg=COLORS['accent']
        )
        self.internet_total_label.pack(pady=PADDING['medium'])
        
        columns = [
            ('estacion', 'Estación', 150),
            ('inicio', 'Inicio', 180),
            ('fin', 'Fin', 180),
            ('costo', 'Costo', 100)
        ]
        
        self.internet_table = DataTable(parent, columns)
        self.internet_table.pack(fill='both', expand=True, padx=PADDING['medium'], pady=(0, PADDING['medium']))
    
    def load_data(self):
        """Carga todos los reportes usando el servicio"""
        try:
            # 1. Resumen
            stats = obtener_resumen_stats()
            self.card_productos.config(text=str(stats['total_productos']))
            self.card_ventas_hoy.config(text=f"${stats['ventas_hoy']:.2f}")
            self.card_ventas_mes.config(text=f"${stats['ventas_mes']:.2f}")
            self.card_sesiones.config(text=str(stats['sesiones_activas']))
            self.card_ingresos_net.config(text=f"${stats['ingresos_internet_hoy']:.2f}")
            
            # 2. Inventario
            inv_data = obtener_valor_inventario()
            self.inventory_total_label.config(text=f"Valor Total: ${inv_data['valor_total']:.2f}")
            
            inv_rows = []
            for p in inv_data['productos']:
                inv_rows.append((
                    p['nombre'],
                    f"${p['precio']:.2f}",
                    p['stock'],
                    f"${p['valor_total']:.2f}"
                ))
            self.inventory_table.insert_data(inv_rows)
            
            # 3. Ventas
            sales_data = obtener_ventas_dia()
            self.sales_total_label.config(text=f"Total Hoy: ${sales_data['total_dia']:.2f}")
            
            sales_rows = []
            for v in sales_data['ventas']:
                sales_rows.append((
                    v['id'],
                    v['fecha'].split(' ')[1], # Solo hora
                    f"${v['total']:.2f}"
                ))
            self.sales_table.insert_data(sales_rows)
            
            # 4. Internet
            net_data = obtener_ingresos_internet()
            self.internet_total_label.config(text=f"Ingresos Históricos: ${net_data['total_historico']:.2f}")
            
            net_rows = []
            for s in net_data['sesiones']:
                net_rows.append((
                    s['estacion'],
                    s['inicio'],
                    s['fin'],
                    f"${s['costo']:.2f}"
                ))
            self.internet_table.insert_data(net_rows)
            
        except Exception as e:
            show_error(f"Error al cargar reportes: {e}")
