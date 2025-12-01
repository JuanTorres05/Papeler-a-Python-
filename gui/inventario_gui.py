"""
Módulo de Inventario GUI
"""
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('..')
from gui.widgets import DataTable, FormField, SearchBar, ModernButton, show_success, show_error, confirm_action
from inventario import agregar_producto, editar_producto, eliminar_producto, buscar_producto
from db import conectar_db

class InventarioModule(tk.Frame):
    """Módulo de gestión de inventario"""
    
    def __init__(self, parent):
        super().__init__(parent, bg="white")
        
        self.create_widgets()
        self.load_data()
    
    def create_widgets(self):
        """Crea los widgets del módulo"""
        # Título
        title_frame = tk.Frame(self, bg="white")
        title_frame.pack(fill='x', pady=(0, 20))
        
        tk.Label(
            title_frame,
            text="📦 Gestión de Inventario",
            font=("Segoe UI", 20, "bold"),
            bg="white"
        ).pack(side='left')
        
        # Botón agregar
        ModernButton(
            title_frame,
            text="+ Agregar Producto",
            command=self.show_add_dialog
        ).pack(side='right')
        
        # Barra de búsqueda
        search_frame = tk.Frame(self, bg="white")
        search_frame.pack(fill='x', pady=(0, 20))
        
        SearchBar(search_frame, on_search=self.search_products).pack(side='left')
        
        ModernButton(
            search_frame,
            text="🔄 Actualizar",
            command=self.load_data,
            bg="#4CAF50"
        ).pack(side='right', padx=(10, 0))
        
        # Tabla de productos
        columns = [
            ('id', 'ID', 60),
            ('nombre', 'Nombre', 250),
            ('precio', 'Precio', 100),
            ('stock', 'Stock', 100)
        ]
        
        self.table = DataTable(self, columns)
        self.table.pack(fill='both', expand=True, pady=(0, 20))
        
        # Botones de acción
        action_frame = tk.Frame(self, bg="white")
        action_frame.pack(fill='x')
        
        ModernButton(
            action_frame,
            text="✏️ Editar",
            command=self.edit_selected,
            bg="#FF9800"
        ).pack(side='left', padx=(0, 10))
        
        ModernButton(
            action_frame,
            text="🗑️ Eliminar",
            command=self.delete_selected,
            bg="#f44336"
        ).pack(side='left')
    
    def load_data(self, search_term=""):
        """Carga los datos en la tabla"""
        try:
            conn = conectar_db()
            cursor = conn.cursor()
            
            if search_term:
                cursor.execute('SELECT * FROM productos WHERE nombre LIKE ? ORDER BY nombre',
                             (f'%{search_term}%',))
            else:
                cursor.execute('SELECT * FROM productos ORDER BY nombre')
            
            productos = cursor.fetchall()
            conn.close()
            
            self.table.insert_data(productos)
        except Exception as e:
            show_error(f"Error al cargar productos: {e}")
    
    def search_products(self, term: str):
        """Busca productos"""
        self.load_data(term)
    
    def show_add_dialog(self):
        """Muestra diálogo para agregar producto"""
        dialog = tk.Toplevel(self)
        dialog.title("Agregar Producto")
        dialog.geometry("400x350")
        dialog.resizable(False, False)
        dialog.transient(self)
        dialog.grab_set()
        
        # Centrar diálogo
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - 200
        y = (dialog.winfo_screenheight() // 2) - 175
        dialog.geometry(f'400x350+{x}+{y}')
        
        # Formulario
        form_frame = tk.Frame(dialog, bg="white")
        form_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        tk.Label(
            form_frame,
            text="Nuevo Producto",
            font=("Segoe UI", 16, "bold"),
            bg="white"
        ).pack(pady=(0, 20))
        
        nombre_field = FormField(form_frame, "Nombre del producto:")
        nombre_field.pack(fill='x')
        
        precio_field = FormField(form_frame, "Precio:")
        precio_field.pack(fill='x')
        
        stock_field = FormField(form_frame, "Stock inicial:")
        stock_field.pack(fill='x')
        
        def save():
            try:
                nombre = nombre_field.get().strip()
                precio = float(precio_field.get())
                stock = int(stock_field.get())
                
                if agregar_producto(nombre, precio, stock):
                    show_success(f"Producto '{nombre}' agregado exitosamente")
                    dialog.destroy()
                    self.load_data()
            except ValueError:
                show_error("Precio y stock deben ser números válidos")
            except Exception as e:
                show_error(f"Error: {e}")
        
        ModernButton(form_frame, text="Guardar", command=save).pack(fill='x', pady=(20, 0))
    
    def edit_selected(self):
        """Edita el producto seleccionado"""
        selected = self.table.get_selected()
        if not selected:
            show_error("Por favor, selecciona un producto")
            return
        
        prod_id, nombre, precio, stock = selected
        
        dialog = tk.Toplevel(self)
        dialog.title("Editar Producto")
        dialog.geometry("400x350")
        dialog.resizable(False, False)
        dialog.transient(self)
        dialog.grab_set()
        
        # Centrar diálogo
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - 200
        y = (dialog.winfo_screenheight() // 2) - 175
        dialog.geometry(f'400x350+{x}+{y}')
        
        # Formulario
        form_frame = tk.Frame(dialog, bg="white")
        form_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        tk.Label(
            form_frame,
            text=f"Editar Producto #{prod_id}",
            font=("Segoe UI", 16, "bold"),
            bg="white"
        ).pack(pady=(0, 20))
        
        nombre_field = FormField(form_frame, "Nombre del producto:")
        nombre_field.set(nombre)
        nombre_field.pack(fill='x')
        
        precio_field = FormField(form_frame, "Precio:")
        precio_field.set(str(precio))
        precio_field.pack(fill='x')
        
        stock_field = FormField(form_frame, "Stock:")
        stock_field.set(str(stock))
        stock_field.pack(fill='x')
        
        def save():
            try:
                new_nombre = nombre_field.get().strip() or None
                new_precio = float(precio_field.get()) if precio_field.get() else None
                new_stock = int(stock_field.get()) if stock_field.get() else None
                
                if editar_producto(prod_id, new_nombre, new_precio, new_stock):
                    show_success("Producto actualizado exitosamente")
                    dialog.destroy()
                    self.load_data()
            except ValueError:
                show_error("Precio y stock deben ser números válidos")
            except Exception as e:
                show_error(f"Error: {e}")
        
        ModernButton(form_frame, text="Guardar Cambios", command=save).pack(fill='x', pady=(20, 0))
    
    def delete_selected(self):
        """Elimina el producto seleccionado"""
        selected = self.table.get_selected()
        if not selected:
            show_error("Por favor, selecciona un producto")
            return
        
        prod_id, nombre, _, _ = selected
        
        if confirm_action(f"¿Estás seguro de eliminar '{nombre}'?"):
            if eliminar_producto(prod_id):
                show_success("Producto eliminado exitosamente")
                self.load_data()
