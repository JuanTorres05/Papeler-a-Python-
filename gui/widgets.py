"""
Componentes reutilizables para la GUI
"""
import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Callable, Optional

class ModernButton(tk.Button):
    """Botón con estilo moderno"""
    def __init__(self, parent, text, command=None, bg="#2196F3", **kwargs):
        # Extraer bg de kwargs si existe para evitar duplicados
        custom_bg = kwargs.pop('bg', bg)
        hover_bg = "#1976D2" if custom_bg == "#2196F3" else custom_bg
        
        super().__init__(
            parent,
            text=text,
            command=command,
            font=("Segoe UI", 10),
            bg=custom_bg,
            fg="white",
            activebackground=hover_bg,
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            padx=20,
            pady=10,
            **kwargs
        )
        
        # Guardar colores para efectos hover
        self.normal_bg = custom_bg
        self.hover_bg = hover_bg
        
        # Efectos hover
        self.bind("<Enter>", lambda e: self.config(bg=self.hover_bg))
        self.bind("<Leave>", lambda e: self.config(bg=self.normal_bg))

class DataTable(ttk.Frame):
    """Tabla reutilizable con Treeview"""
    def __init__(self, parent, columns: List[tuple], **kwargs):
        super().__init__(parent, **kwargs)
        
        # Crear Treeview
        self.tree = ttk.Treeview(self, columns=[col[0] for col in columns], show='headings', height=15)
        
        # Configurar columnas
        for col_id, col_name, width in columns:
            self.tree.heading(col_id, text=col_name)
            self.tree.column(col_id, width=width, anchor='center')
        
        # Scrollbars
        vsb = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Estilo alternado de filas
        self.tree.tag_configure('oddrow', background='#f0f0f0')
        self.tree.tag_configure('evenrow', background='white')
    
    def insert_data(self, data: List[tuple]):
        """Inserta datos en la tabla"""
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Insertar nuevos datos
        for idx, row in enumerate(data):
            tag = 'evenrow' if idx % 2 == 0 else 'oddrow'
            self.tree.insert('', 'end', values=row, tags=(tag,))
    
    def get_selected(self) -> Optional[tuple]:
        """Obtiene la fila seleccionada"""
        selection = self.tree.selection()
        if selection:
            return self.tree.item(selection[0])['values']
        return None
    
    def clear(self):
        """Limpia la tabla"""
        for item in self.tree.get_children():
            self.tree.delete(item)

class FormField(ttk.Frame):
    """Campo de formulario con etiqueta"""
    def __init__(self, parent, label: str, field_type: str = "entry", **kwargs):
        super().__init__(parent)
        
        # Etiqueta
        ttk.Label(self, text=label, font=("Segoe UI", 10)).pack(anchor='w', pady=(0, 5))
        
        # Campo
        if field_type == "entry":
            self.widget = ttk.Entry(self, font=("Segoe UI", 10), **kwargs)
        elif field_type == "text":
            self.widget = tk.Text(self, font=("Segoe UI", 10), height=4, **kwargs)
        elif field_type == "spinbox":
            self.widget = ttk.Spinbox(self, font=("Segoe UI", 10), **kwargs)
        
        self.widget.pack(fill='x', pady=(0, 10))
    
    def get(self) -> str:
        """Obtiene el valor del campo"""
        if isinstance(self.widget, tk.Text):
            return self.widget.get("1.0", "end-1c")
        return self.widget.get()
    
    def set(self, value: str):
        """Establece el valor del campo"""
        if isinstance(self.widget, tk.Text):
            self.widget.delete("1.0", "end")
            self.widget.insert("1.0", value)
        else:
            self.widget.delete(0, 'end')
            self.widget.insert(0, value)
    
    def clear(self):
        """Limpia el campo"""
        if isinstance(self.widget, tk.Text):
            self.widget.delete("1.0", "end")
        else:
            self.widget.delete(0, 'end')

class SearchBar(ttk.Frame):
    """Barra de búsqueda con botón"""
    def __init__(self, parent, on_search: Callable, placeholder: str = "Buscar...", **kwargs):
        super().__init__(parent, **kwargs)
        
        self.on_search = on_search
        
        # Entry
        self.entry = ttk.Entry(self, font=("Segoe UI", 10), width=40)
        self.entry.pack(side='left', padx=(0, 10))
        self.entry.insert(0, placeholder)
        self.entry.bind('<FocusIn>', self._on_focus_in)
        self.entry.bind('<FocusOut>', self._on_focus_out)
        self.entry.bind('<Return>', lambda e: self.on_search(self.get()))
        
        self.placeholder = placeholder
        self.has_placeholder = True
        
        # Botón
        btn = ModernButton(self, text="🔍 Buscar", command=lambda: self.on_search(self.get()))
        btn.pack(side='left')
    
    def _on_focus_in(self, event):
        if self.has_placeholder:
            self.entry.delete(0, 'end')
            self.entry.config(foreground='black')
            self.has_placeholder = False
    
    def _on_focus_out(self, event):
        if not self.entry.get():
            self.entry.insert(0, self.placeholder)
            self.entry.config(foreground='gray')
            self.has_placeholder = True
    
    def get(self) -> str:
        """Obtiene el texto de búsqueda"""
        if self.has_placeholder:
            return ""
        return self.entry.get()
    
    def clear(self):
        """Limpia la búsqueda"""
        self.entry.delete(0, 'end')
        self.entry.insert(0, self.placeholder)
        self.entry.config(foreground='gray')
        self.has_placeholder = True

def show_success(message: str):
    """Muestra mensaje de éxito"""
    messagebox.showinfo("Éxito", message)

def show_error(message: str):
    """Muestra mensaje de error"""
    messagebox.showerror("Error", message)

def show_warning(message: str):
    """Muestra mensaje de advertencia"""
    messagebox.showwarning("Advertencia", message)

def confirm_action(message: str) -> bool:
    """Muestra diálogo de confirmación"""
    return messagebox.askyesno("Confirmar", message)
