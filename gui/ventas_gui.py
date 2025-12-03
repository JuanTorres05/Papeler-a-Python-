"""
Módulo de Ventas GUI - Diseño POS (Punto de Venta)
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import sys
sys.path.append('..')
from gui.widgets import DataTable, ModernButton, SearchBar, show_error, show_success, confirm_action
from gui.styles import COLORS, FONTS, PADDING, DIMENSIONS
from db import conectar_db
from services.ventas_service import procesar_venta

class VentasModule(tk.Frame):
    """Módulo de registro de ventas profesional"""
    
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS['background'])
        
        self.carrito = []
        self.create_widgets()
        self.load_productos()
    
    def create_widgets(self):
        """Crea la interfaz profesional tipo POS"""
        # Container principal
        main_container = tk.Frame(self, bg=COLORS['background'])
        main_container.pack(fill='both', expand=True, padx=PADDING['medium'], pady=PADDING['medium'])
        
        # --- COLUMNA IZQUIERDA: TICKET DE VENTA (60%) ---
        left_panel = tk.Frame(main_container, bg=COLORS['surface'])
        left_panel.pack(side='left', fill='both', expand=True, padx=(0, PADDING['medium']))
        
        # Header Ticket
        ticket_header = tk.Frame(left_panel, bg=COLORS['primary'], height=50)
        ticket_header.pack(fill='x')
        ticket_header.pack_propagate(False)
        
        tk.Label(
            ticket_header,
            text="🧾 Ticket de Venta",
            font=FONTS['heading'],
            bg=COLORS['primary'],
            fg='white'
        ).pack(side='left', padx=PADDING['medium'])
        
        # Area de Totales y Acciones (Bottom)
        # Empaquetamos esto primero al fondo para asegurar visibilidad
        bottom_area = tk.Frame(left_panel, bg=COLORS['surface'], padx=PADDING['medium'], pady=PADDING['medium'])
        bottom_area.pack(side='bottom', fill='x')
        
        # Total Gigante
        total_frame = tk.Frame(bottom_area, bg=COLORS['background'], relief=tk.RIDGE, borderwidth=1)
        total_frame.pack(fill='x', pady=(0, PADDING['medium']))
        
        tk.Label(
            total_frame,
            text="TOTAL A PAGAR",
            font=FONTS['subheading'],
            bg=COLORS['background'],
            fg=COLORS['text_secondary']
        ).pack(pady=(10, 0))
        
        self.total_label = tk.Label(
            total_frame,
            text="$0.00",
            font=("Segoe UI", 48, "bold"), # Fuente muy grande para el total
            bg=COLORS['background'],
            fg=COLORS['success']
        )
        self.total_label.pack(pady=(0, 10))
        
        # Botones de Acción Principal
        actions_grid = tk.Frame(bottom_area, bg=COLORS['surface'])
        actions_grid.pack(fill='x')
        
        ModernButton(
            actions_grid,
            text="🗑️ Limpiar",
            command=self.clear_cart,
            type='ghost',
            width=15
        ).pack(side='left', padx=(0, PADDING['small']))
        
        ModernButton(
            actions_grid,
            text="❌ Quitar Item",
            command=self.remove_from_cart,
            type='danger',
            width=15
        ).pack(side='left', padx=(0, PADDING['small']))
        
        ModernButton(
            actions_grid,
            text="✅ COBRAR (F12)",
            command=self.process_sale,
            type='success'
        ).pack(side='right', fill='x', expand=True)

        # Tabla del Ticket (Centro)
        ticket_columns = [
            ('producto', 'Producto', 300),
            ('cant', 'Cant.', 80),
            ('precio', 'Precio Unit.', 100),
            ('total', 'Total', 120)
        ]
        self.cart_table = DataTable(left_panel, ticket_columns)
        self.cart_table.pack(side='top', fill='both', expand=True, padx=PADDING['medium'], pady=PADDING['medium'])


        # --- COLUMNA DERECHA: CATÁLOGO (40%) ---
        right_panel = tk.Frame(main_container, bg=COLORS['background'], width=400)
        right_panel.pack(side='right', fill='both', expand=False)
        right_panel.pack_propagate(False) # Mantener ancho fijo
        
        # Buscador
        search_frame = tk.Frame(right_panel, bg=COLORS['surface'], padx=PADDING['medium'], pady=PADDING['medium'])
        search_frame.pack(fill='x', pady=(0, PADDING['medium']))
        
        tk.Label(search_frame, text="🔍 Buscar Producto:", font=FONTS['body_bold'], bg=COLORS['surface']).pack(anchor='w')
        self.search_bar = SearchBar(search_frame, on_search=self.load_productos, placeholder="Nombre o Código...")
        self.search_bar.pack(fill='x', pady=(5, 0))
        
        # Controles de Cantidad
        qty_frame = tk.Frame(right_panel, bg=COLORS['surface'], padx=PADDING['medium'], pady=PADDING['medium'])
        qty_frame.pack(fill='x', pady=(0, PADDING['medium']))
        
        tk.Label(qty_frame, text="Cantidad:", font=FONTS['body_bold'], bg=COLORS['surface']).pack(side='left')
        
        self.cantidad_var = tk.StringVar(value="1")
        self.cantidad_entry = ttk.Spinbox(qty_frame, from_=1, to=100, textvariable=self.cantidad_var, width=5, font=FONTS['body'])
        self.cantidad_entry.pack(side='left', padx=PADDING['medium'])
        
        ModernButton(
            qty_frame,
            text="⬇ Agregar",
            command=self.add_to_cart,
            type='secondary'
        ).pack(side='right')

        # Lista de Productos
        products_frame = tk.Frame(right_panel, bg=COLORS['surface'])
        products_frame.pack(fill='both', expand=True)
        
        tk.Label(
            products_frame,
            text="Catálogo",
            font=FONTS['subheading'],
            bg=COLORS['surface'],
            fg=COLORS['text_secondary']
        ).pack(fill='x', padx=PADDING['medium'], pady=(PADDING['medium'], 0))
        
        prod_columns = [
            ('id', 'ID', 60),
            ('nombre', 'Producto', 200),
            ('precio', 'Precio', 80),
            ('stock', 'Stock', 60)
        ]
        self.productos_table = DataTable(products_frame, prod_columns)
        self.productos_table.pack(fill='both', expand=True, padx=PADDING['medium'], pady=PADDING['medium'])
        
        # Bindings
        self.productos_table.tree.bind('<Double-1>', lambda e: self.add_to_cart())
        self.productos_table.tree.bind('<Return>', lambda e: self.add_to_cart())
        self.bind_all('<F12>', lambda e: self.process_sale())
    
    def load_productos(self, search_term=""):
        """Carga productos"""
        try:
            conn = conectar_db()
            cursor = conn.cursor()
            
            if search_term:
                cursor.execute(
                    'SELECT * FROM productos WHERE (nombre LIKE ? OR CAST(id AS TEXT) = ?) AND stock > 0 ORDER BY nombre',
                    (f'%{search_term}%', search_term)
                )
            else:
                cursor.execute('SELECT * FROM productos WHERE stock > 0 ORDER BY nombre')
            
            productos = cursor.fetchall()
            conn.close()
            
            # Formatear para tabla
            formatted = []
            for p in productos:
                # Guardamos ID oculto en la referencia del item si fuera necesario, 
                # pero DataTable usa valores visuales.
                # Para simplificar, usaremos el ID como primer valor oculto o lo buscaremos por nombre/precio
                # En este diseño simplificado, mostramos: Nombre, Precio, Stock
                # El ID lo necesitamos para la lógica.
                # DataTable de widgets.py inserta lo que le damos.
                # Vamos a incluir el ID en la data pero no en las columnas visibles si no queremos.
                # Pero DataTable crea columnas basadas en la lista de columnas.
                # Truco: Incluir ID en la tupla pero definir columnas que lo muestren o no.
                # En este caso, mostraremos ID al principio para debug/claridad o lo ocultamos.
                # El diseño anterior mostraba ID. Aquí lo ocultaremos visualmente si queremos "caja comercial",
                # pero para seleccionar necesitamos el ID.
                # Vamos a meter el ID en la tupla, y la tabla mostrará las columnas definidas.
                # Si definimos 3 columnas, mostrará las 3 primeras.
                # Así que pondremos el ID al final o usaremos un map.
                # Mejor: Mostremos el ID pequeño o usémoslo para lógica.
                
                # Para mantener compatibilidad con add_to_cart que lee de la selección:
                # add_to_cart lee: selected = self.productos_table.get_selected()
                # Y espera: prod_id, nombre, precio, stock
                
                # Vamos a mostrar: ID, Nombre, Precio, Stock
                # Pero en el diseño definimos: Nombre, Precio, Stock
                # Ajustemos las columnas para incluir ID oculto o visible.
                # Haremos ID visible pero pequeño.
                formatted.append((p[0], p[1], f"${p[2]:.2f}", p[3]))
                
            # Re-definimos columnas para incluir ID si no estaba
            # En create_widgets definimos: nombre, precio, stock.
            # DataTable.insert_data espera coincidir.
            # Vamos a actualizar create_widgets para incluir ID.
            
            self.productos_table.insert_data(formatted)
            
            # Auto-seleccionar único
            if len(productos) == 1:
                children = self.productos_table.tree.get_children()
                if children:
                    self.productos_table.tree.selection_set(children[0])
                    self.productos_table.tree.focus(children[0])
                    
        except Exception as e:
            show_error(f"Error al cargar productos: {e}")
    
    def add_to_cart(self):
        """Agrega al carrito"""
        selected = self.productos_table.get_selected()
        if not selected:
            # Intentar primer resultado si hay búsqueda
            if self.search_bar.get():
                children = self.productos_table.tree.get_children()
                if children:
                    item = self.productos_table.tree.item(children[0])
                    selected = item['values']
                else:
                    show_error("Producto no encontrado")
                    return
            else:
                show_error("Selecciona un producto")
                return
        
        try:
            # DataTable devuelve los valores como strings
            # Estructura esperada: ID, Nombre, Precio, Stock
            # Pero nuestras columnas son: Nombre, Precio, Stock... Espera, en create_widgets definí 3 columnas.
            # Y en load_data inserté 4 valores. Treeview mostrará los 3 primeros si hay 3 columnas definidas?
            # No, Treeview muestra valores según columnas.
            # CORRECCIÓN: Debo alinear columnas y datos.
            
            # Recuperamos datos crudos.
            # Si definí 3 columnas, get_selected devolverá 3 valores?
            # Depende de la implementación de DataTable.
            # Asumamos que necesitamos el ID.
            # Voy a forzar que el ID sea la primera columna siempre para simplificar la lógica.
            
            prod_id = int(selected[0])
            nombre = str(selected[1])
            precio = float(str(selected[2]).replace('$', ''))
            stock = int(selected[3])
            
            cantidad = int(self.cantidad_var.get())
            
            if cantidad <= 0:
                show_error("Cantidad inválida")
                return
            
            # Verificar stock en carrito
            current_in_cart = 0
            for item in self.carrito:
                if item[0] == prod_id:
                    current_in_cart = item[3]
                    break
            
            if (current_in_cart + cantidad) > stock:
                show_error(f"Stock insuficiente. Disp: {stock - current_in_cart}")
                return

            # Actualizar carrito
            found = False
            for i, item in enumerate(self.carrito):
                if item[0] == prod_id:
                    self.carrito[i] = (prod_id, nombre, precio, item[3] + cantidad)
                    found = True
                    break
            
            if not found:
                self.carrito.append((prod_id, nombre, precio, cantidad))
            
            self.update_cart_display()
            self.cantidad_var.set("1")
            self.search_bar.entry.delete(0, 'end')
            self.search_bar.entry.focus()
            
        except Exception as e:
            # Si falla el parsing es porque las columnas no coinciden
            show_error(f"Error al agregar: {e}")
            # Fix rápido: Asegurar columnas en create_widgets
    
    def remove_from_cart(self):
        """Quita del carrito"""
        selected = self.cart_table.get_selected()
        if selected:
            nombre_sel = selected[0] # Nombre es primera columna en ticket
            for i, item in enumerate(self.carrito):
                if item[1] == nombre_sel:
                    self.carrito.pop(i)
                    break
            self.update_cart_display()
    
    def update_cart_display(self):
        """Actualiza visualización del ticket"""
        formatted = []
        total = 0
        for _, nombre, precio, cantidad in self.carrito:
            subtotal = precio * cantidad
            total += subtotal
            formatted.append((nombre, cantidad, f"${precio:.2f}", f"${subtotal:.2f}"))
        
        self.cart_table.insert_data(formatted)
        self.total_label.config(text=f"${total:.2f}")
    
    def clear_cart(self):
        if self.carrito and confirm_action("¿Limpiar todo el ticket?"):
            self.carrito.clear()
            self.update_cart_display()
    
    def process_sale(self):
        if not self.carrito:
            show_error("El ticket está vacío")
            return
        
        total = sum(p * c for _, _, p, c in self.carrito)
        
        if not confirm_action(f"¿Cobrar ${total:.2f}?"):
            return
        
        items_venta = [(item[0], item[3]) for item in self.carrito]
        
        try:
            resultado = procesar_venta(items_venta)
            
            if resultado['success']:
                data = resultado['data']
                show_success(f"✓ Venta #{data['venta_id']} Exitosa\nTotal: ${data['total']:.2f}")
                
                self.carrito.clear()
                self.update_cart_display()
                self.load_productos()
            else:
                show_error(f"Error: {resultado['message']}")
            
        except Exception as e:
            show_error(f"Error crítico: {e}")
