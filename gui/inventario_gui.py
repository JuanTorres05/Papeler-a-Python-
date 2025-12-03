"""
Módulo de Inventario GUI - Diseño Moderno
"""
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('..')
from gui.widgets import DataTable, FormField, SearchBar, ModernButton, show_success, show_error, confirm_action
from gui.styles import COLORS, FONTS, PADDING, DIMENSIONS
from services.inventario_service import agregar_producto, editar_producto, eliminar_producto, buscar_producto, obtener_inventario

class InventarioModule(tk.Frame):
    """Módulo de gestión de inventario moderno"""
    
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS['background'])
        
        self.create_widgets()
        self.load_data()
    
    def create_widgets(self):
        """Crea los widgets del módulo"""
        # Header del módulo
        header = tk.Frame(self, bg=COLORS['background'])
        header.pack(fill='x', pady=(0, PADDING['large']))
        
        tk.Label(
            header,
            text="📦 Gestión de Inventario",
            font=FONTS['subtitle'],
            bg=COLORS['background'],
            fg=COLORS['text_primary']
        ).pack(side='left')
        
        # Botón agregar
        ModernButton(
            header,
            text="+ Nuevo Producto",
            command=self.show_add_dialog,
            type='primary'
        ).pack(side='right')
        
        # Barra de herramientas (Búsqueda y Filtros)
        toolbar = tk.Frame(self, bg=COLORS['surface'], padx=PADDING['medium'], pady=PADDING['medium'])
        toolbar.pack(fill='x', pady=(0, PADDING['medium']))
        
        # Búsqueda
        SearchBar(toolbar, on_search=self.search_products, placeholder="Buscar por nombre...").pack(side='left')
        
        # Botón Actualizar
        ModernButton(
            toolbar,
            text="🔄 Actualizar",
            command=lambda: self.load_data(),
            type='ghost'
        ).pack(side='right')
        
        # Botones de acción (Floating bar o Bottom bar)
        # IMPORTANTE: Empaquetar esto ANTES de la tabla y al fondo para asegurar visibilidad
        action_bar = tk.Frame(self, bg=COLORS['background'])
        action_bar.pack(side='bottom', fill='x', pady=PADDING['medium'])
        
        ModernButton(
            action_bar,
            text="✏️ Editar Seleccionado",
            command=self.edit_selected,
            type='warning'
        ).pack(side='left', padx=(0, PADDING['medium']))
        
        ModernButton(
            action_bar,
            text="🗑️ Eliminar Seleccionado",
            command=self.delete_selected,
            type='danger'
        ).pack(side='left')

        # Tabla de productos
        columns = [
            ('id', 'ID', 80),
            ('nombre', 'Nombre del Producto', 400),
            ('precio', 'Precio Unitario ($)', 150),
            ('stock', 'Stock Disponible', 150)
        ]
        
        self.table = DataTable(self, columns, height=18)
        self.table.pack(side='top', fill='both', expand=True, pady=(0, PADDING['medium']))
    
    def load_data(self, search_term=""):
        """Carga los datos en la tabla"""
        try:
            if search_term:
                productos = buscar_producto(search_term)
            else:
                productos = obtener_inventario()
            
            # Formatear precio para mostrar
            formatted_products = []
            for p in productos:
                formatted_products.append((
                    p[0],
                    p[1],
                    f"${p[2]:.2f}",
                    p[3]
                ))
            
            self.table.insert_data(formatted_products)
        except Exception as e:
            show_error(f"Error al cargar productos: {e}")
    
    def search_products(self, term: str):
        """Busca productos"""
        self.load_data(term)
    
    def show_add_dialog(self):
        """Muestra diálogo para agregar producto"""
        self._show_product_dialog("Agregar Producto", self._save_new_product)
        
    def show_edit_dialog(self, product_data):
        """Muestra diálogo para editar producto"""
        self._show_product_dialog("Editar Producto", 
                                lambda data: self._save_edited_product(product_data[0], data),
                                initial_data=product_data)

    def _show_product_dialog(self, title, save_callback, initial_data=None):
        dialog = tk.Toplevel(self)
        dialog.title(title)
        dialog.geometry("450x450")
        dialog.resizable(False, False)
        dialog.configure(bg=COLORS['background'])
        dialog.transient(self)
        dialog.grab_set()
        
        # Centrar
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - 225
        y = (dialog.winfo_screenheight() // 2) - 225
        dialog.geometry(f'+{x}+{y}')
        
        # Header
        tk.Label(
            dialog,
            text=title,
            font=FONTS['heading'],
            bg=COLORS['background'],
            fg=COLORS['text_primary']
        ).pack(pady=PADDING['large'])
        
        # Form Container
        form = tk.Frame(dialog, bg=COLORS['surface'], padx=PADDING['large'], pady=PADDING['large'])
        form.pack(fill='both', expand=True, padx=PADDING['large'], pady=(0, PADDING['large']))
        
        nombre_field = FormField(form, "Nombre del producto:")
        nombre_field.pack(fill='x', pady=(0, PADDING['medium']))
        
        precio_field = FormField(form, "Precio ($):")
        precio_field.pack(fill='x', pady=(0, PADDING['medium']))
        
        stock_field = FormField(form, "Stock inicial:", field_type="spinbox", from_=0, to=9999)
        stock_field.pack(fill='x', pady=(0, PADDING['large']))
        
        if initial_data:
            nombre_field.set(initial_data[1])
            precio_field.set(str(initial_data[2]).replace('$', ''))
            stock_field.set(str(initial_data[3]))
            
        def on_save():
            try:
                data = {
                    'nombre': nombre_field.get().strip(),
                    'precio': float(precio_field.get()),
                    'stock': int(stock_field.get())
                }
                if save_callback(data):
                    dialog.destroy()
            except ValueError:
                show_error("Precio y stock deben ser números válidos")
            except Exception as e:
                show_error(f"Error: {e}")

        ModernButton(form, text="Guardar", command=on_save, type='primary').pack(fill='x', pady=(PADDING['medium'], 0))

    def _save_new_product(self, data):
        try:
            if agregar_producto(data['nombre'], data['precio'], data['stock']):
                show_success(f"Producto '{data['nombre']}' agregado exitosamente")
                self.load_data()
                return True
        except Exception as e:
            show_error(str(e))
        return False

    def _save_edited_product(self, prod_id, data):
        try:
            if editar_producto(prod_id, data['nombre'], data['precio'], data['stock']):
                show_success("Producto actualizado exitosamente")
                self.load_data()
                return True
        except Exception as e:
            show_error(str(e))
        return False

    def edit_selected(self):
        """Edita el producto seleccionado"""
        selected = self.table.get_selected()
        if not selected:
            show_error("Por favor, selecciona un producto")
            return
        
        # Necesitamos recuperar el ID original y valores sin formato
        # En este caso simple, el ID está en la columna 0
        self.show_edit_dialog(selected)
    
    def delete_selected(self):
        """Elimina el producto seleccionado"""
        selected = self.table.get_selected()
        if not selected:
            show_error("Por favor, selecciona un producto")
            return
        
        prod_id, nombre, _, _ = selected
        
        if confirm_action(f"¿Estás seguro de eliminar '{nombre}'?"):
            try:
                if eliminar_producto(prod_id):
                    show_success("Producto eliminado exitosamente")
                    self.load_data()
            except Exception as e:
                show_error(str(e))
