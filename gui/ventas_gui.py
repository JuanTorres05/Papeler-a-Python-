"""
Módulo de Ventas GUI - Versión Profesional
"""
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
import sys
sys.path.append('..')
from gui.widgets import DataTable
from gui.styles import COLORS, FONTS, PADDING
from db import conectar_db

class VentasModule(tk.Frame):
    """Módulo de registro de ventas profesional"""
    
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS['background'])
        
        self.carrito = []
        self.create_widgets()
        self.load_productos()
    
    def create_widgets(self):
        """Crea la interfaz profesional"""
        # Header
        header = tk.Frame(self, bg=COLORS['surface'], height=80)
        header.pack(fill='x', padx=PADDING['large'], pady=(0, PADDING['large']))
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="💰 Punto de Venta",
            font=FONTS['title'],
            bg=COLORS['surface'],
            fg=COLORS['text_primary']
        ).pack(side='left', padx=PADDING['large'], pady=PADDING['large'])
        
        # Container principal con sombra
        main_container = tk.Frame(self, bg=COLORS['background'])
        main_container.pack(fill='both', expand=True, padx=PADDING['large'], pady=(0, PADDING['large']))
        
        # Panel izquierdo - Productos
        left_panel = tk.Frame(main_container, bg=COLORS['surface'], relief=tk.RAISED, borderwidth=1)
        left_panel.pack(side='left', fill='both', expand=True, padx=(0, PADDING['medium']))
        
        # Búsqueda
        search_container = tk.Frame(left_panel, bg=COLORS['surface'])
        search_container.pack(fill='x', padx=PADDING['large'], pady=PADDING['large'])
        
        tk.Label(
            search_container,
            text="Buscar Producto",
            font=FONTS['heading'],
            bg=COLORS['surface'],
            fg=COLORS['text_primary']
        ).pack(anchor='w', pady=(0, PADDING['small']))
        
        search_frame = tk.Frame(search_container, bg=COLORS['surface'])
        search_frame.pack(fill='x')
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.search_productos())
        
        search_entry = ttk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=FONTS['body']
        )
        search_entry.pack(side='left', fill='x', expand=True, ipady=8)
        search_entry.focus()
        
        # Tabla de productos
        table_frame = tk.Frame(left_panel, bg=COLORS['surface'])
        table_frame.pack(fill='both', expand=True, padx=PADDING['large'], pady=(0, PADDING['large']))
        
        columns = [
            ('id', 'Código', 80),
            ('nombre', 'Producto', 280),
            ('precio', 'Precio', 100),
            ('stock', 'Stock', 80)
        ]
        
        self.productos_table = DataTable(table_frame, columns)
        self.productos_table.pack(fill='both', expand=True)
        self.productos_table.tree.bind('<Double-1>', lambda e: self.add_to_cart())
        
        # Panel de agregar
        add_panel = tk.Frame(left_panel, bg='#E3F2FD', relief=tk.RAISED, borderwidth=1)
        add_panel.pack(fill='x', padx=PADDING['large'], pady=(0, PADDING['large']))
        
        add_inner = tk.Frame(add_panel, bg='#E3F2FD')
        add_inner.pack(fill='x', padx=PADDING['large'], pady=PADDING['large'])
        
        tk.Label(
            add_inner,
            text="Cantidad:",
            font=FONTS['body_bold'],
            bg='#E3F2FD'
        ).pack(side='left', padx=(0, PADDING['medium']))
        
        self.cantidad_var = tk.StringVar(value="1")
        cantidad_entry = ttk.Entry(
            add_inner,
            textvariable=self.cantidad_var,
            font=FONTS['body'],
            width=8,
            justify='center'
        )
        cantidad_entry.pack(side='left', padx=(0, PADDING['large']), ipady=6)
        
        add_btn = tk.Button(
            add_inner,
            text="➕ Agregar al Carrito",
            command=self.add_to_cart,
            font=FONTS['button_large'],
            bg=COLORS['secondary'],
            fg='white',
            activebackground=COLORS['secondary_dark'],
            relief=tk.FLAT,
            cursor='hand2',
            padx=40,
            pady=12
        )
        add_btn.pack(side='left', fill='x', expand=True)
        
        # Bindings
        search_entry.bind('<Return>', lambda e: self.add_to_cart())
        cantidad_entry.bind('<Return>', lambda e: self.add_to_cart())
        
        # Panel derecho - Carrito
        right_panel = tk.Frame(main_container, bg=COLORS['surface'], width=450, relief=tk.RAISED, borderwidth=1)
        right_panel.pack(side='right', fill='y')
        right_panel.pack_propagate(False)
        
        # Header del carrito
        cart_header = tk.Frame(right_panel, bg=COLORS['primary'], height=60)
        cart_header.pack(fill='x')
        cart_header.pack_propagate(False)
        
        tk.Label(
            cart_header,
            text="🛒 Carrito de Compra",
            font=FONTS['subtitle'],
            bg=COLORS['primary'],
            fg='white'
        ).pack(pady=PADDING['large'])
        
        # Lista del carrito
        list_container = tk.Frame(right_panel, bg=COLORS['surface'])
        list_container.pack(fill='both', expand=True, padx=PADDING['large'], pady=PADDING['large'])
        
        scrollbar = tk.Scrollbar(list_container)
        scrollbar.pack(side='right', fill='y')
        
        self.carrito_listbox = tk.Listbox(
            list_container,
            font=FONTS['mono'],
            bg='white',
            relief=tk.FLAT,
            borderwidth=1,
            highlightthickness=1,
            highlightbackground=COLORS['divider'],
            yscrollcommand=scrollbar.set
        )
        self.carrito_listbox.pack(side='left', fill='both', expand=True)
        scrollbar.config(command=self.carrito_listbox.yview)
        
        # Botón quitar
        tk.Button(
            right_panel,
            text="🗑️ Quitar Seleccionado",
            command=self.remove_from_cart,
            font=FONTS['body'],
            bg=COLORS['error'],
            fg='white',
            activebackground=COLORS['error_dark'],
            relief=tk.FLAT,
            cursor='hand2',
            pady=10
        ).pack(fill='x', padx=PADDING['large'], pady=(0, PADDING['medium']))
        
        # Total
        total_frame = tk.Frame(right_panel, bg='#E8F5E9')
        total_frame.pack(fill='x', padx=PADDING['large'], pady=(PADDING['medium'], PADDING['large']))
        
        tk.Label(
            total_frame,
            text="TOTAL A PAGAR",
            font=FONTS['heading'],
            bg='#E8F5E9',
            fg=COLORS['text_secondary']
        ).pack(pady=(PADDING['large'], PADDING['small']))
        
        self.total_label = tk.Label(
            total_frame,
            text="$0.00",
            font=FONTS['number'],
            bg='#E8F5E9',
            fg=COLORS['secondary_dark']
        )
        self.total_label.pack(pady=(0, PADDING['large']))
        
        # Botones de acción
        btn_frame = tk.Frame(right_panel, bg=COLORS['surface'])
        btn_frame.pack(fill='x', padx=PADDING['large'], pady=(0, PADDING['large']))
        
        tk.Button(
            btn_frame,
            text="✓ PROCESAR VENTA",
            command=self.process_sale,
            font=FONTS['button_large'],
            bg=COLORS['secondary'],
            fg='white',
            activebackground=COLORS['secondary_dark'],
            relief=tk.FLAT,
            cursor='hand2',
            pady=18
        ).pack(fill='x', pady=(0, PADDING['small']))
        
        tk.Button(
            btn_frame,
            text="🗑️ Limpiar Carrito",
            command=self.clear_cart,
            font=FONTS['body'],
            bg=COLORS['accent'],
            fg='white',
            activebackground='#F57C00',
            relief=tk.FLAT,
            cursor='hand2',
            pady=12
        ).pack(fill='x')
        
        # Atajos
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
            
            self.productos_table.insert_data(productos)
            
            if len(productos) == 1:
                children = self.productos_table.tree.get_children()
                if children:
                    self.productos_table.tree.selection_set(children[0])
                    
        except Exception as e:
            messagebox.showerror("Error", f"Error al cargar productos: {e}")
    
    def search_productos(self):
        """Búsqueda en tiempo real"""
        self.load_productos(self.search_var.get())
    
    def add_to_cart(self):
        """Agrega al carrito"""
        selected = self.productos_table.get_selected()
        if not selected:
            messagebox.showwarning("Advertencia", "Selecciona un producto")
            return
        
        # Convertir valores a tipos correctos
        prod_id = int(selected[0])
        nombre = str(selected[1])
        precio = float(selected[2])
        stock = int(selected[3])
        
        try:
            cantidad = int(self.cantidad_var.get())
            
            if cantidad <= 0:
                messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
                return
            
            if cantidad > stock:
                messagebox.showerror("Error", f"Stock insuficiente\nDisponible: {stock}")
                return
            
            # Verificar si ya está
            for i, item in enumerate(self.carrito):
                if item[0] == prod_id:
                    nueva_cant = item[3] + cantidad
                    if nueva_cant > stock:
                        messagebox.showerror("Error", f"Stock insuficiente\nDisponible: {stock}")
                        return
                    self.carrito[i] = (prod_id, nombre, precio, nueva_cant)
                    self.update_cart_display()
                    self.cantidad_var.set("1")
                    self.search_var.set("")
                    return
            
            self.carrito.append((prod_id, nombre, precio, cantidad))
            self.update_cart_display()
            self.cantidad_var.set("1")
            self.search_var.set("")
            
        except ValueError:
            messagebox.showerror("Error", "Cantidad inválida")
    
    def remove_from_cart(self):
        """Quita del carrito"""
        sel = self.carrito_listbox.curselection()
        if sel:
            self.carrito.pop(sel[0])
            self.update_cart_display()
    
    def update_cart_display(self):
        """Actualiza carrito"""
        self.carrito_listbox.delete(0, tk.END)
        total = 0
        
        for _, nombre, precio, cantidad in self.carrito:
            subtotal = precio * cantidad
            total += subtotal
            line = f"{nombre[:22]:22} x{cantidad:3}  ${subtotal:9.2f}"
            self.carrito_listbox.insert(tk.END, line)
        
        self.total_label.config(text=f"${total:.2f}")
    
    def clear_cart(self):
        """Limpia carrito"""
        if self.carrito:
            if messagebox.askyesno("Confirmar", "¿Limpiar todo el carrito?"):
                self.carrito.clear()
                self.update_cart_display()
                self.search_var.set("")
    
    def process_sale(self):
        """Procesa venta"""
        if not self.carrito:
            messagebox.showwarning("Advertencia", "El carrito está vacío")
            return
        
        total = sum(p * c for _, _, p, c in self.carrito)
        
        # Confirmación
        if not messagebox.askyesno("Confirmar Venta", f"¿Procesar venta por ${total:.2f}?"):
            return
        
        try:
            conn = conectar_db()
            cursor = conn.cursor()
            
            fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.execute('INSERT INTO ventas (fecha, total) VALUES (?, ?)', (fecha, total))
            venta_id = cursor.lastrowid
            
            for prod_id, _, _, cantidad in self.carrito:
                cursor.execute(
                    'INSERT INTO detalles_ventas (venta_id, producto_id, cantidad) VALUES (?, ?, ?)',
                    (venta_id, prod_id, cantidad)
                )
                cursor.execute('UPDATE productos SET stock = stock - ? WHERE id = ?', (cantidad, prod_id))
            
            conn.commit()
            conn.close()
            
            messagebox.showinfo(
                "Venta Exitosa",
                f"✓ Venta #{venta_id} registrada\n\nTotal: ${total:.2f}\n\n¡Gracias por su compra!"
            )
            
            self.carrito.clear()
            self.update_cart_display()
            self.load_productos()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error al procesar venta:\n{e}")
            try:
                conn.rollback()
            except:
                pass
