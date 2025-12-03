"""
Componentes reutilizables para la GUI - Versión Mejorada
"""
import tkinter as tk
from tkinter import ttk, messagebox
from typing import List, Callable, Optional, Union, Tuple
from gui.styles import COLORS, FONTS, PADDING, DIMENSIONS

class ModernButton(tk.Button):
    """Botón con estilo moderno y efectos hover"""
    def __init__(self, parent, text, command=None, bg=COLORS['primary'], type='primary', **kwargs):
        
        # Determinar colores basados en el tipo
        if type == 'primary':
            self.normal_bg = COLORS['primary']
            self.hover_bg = COLORS['primary_dark']
            self.fg_color = 'white'
        elif type == 'secondary':
            self.normal_bg = COLORS['secondary']
            self.hover_bg = COLORS['secondary_dark']
            self.fg_color = 'white'
        elif type == 'danger':
            self.normal_bg = COLORS['error']
            self.hover_bg = COLORS['error_dark']
            self.fg_color = 'white'
        elif type == 'warning':
            self.normal_bg = COLORS['accent']
            self.hover_bg = COLORS['accent_hover']
            self.fg_color = 'white'
        elif type == 'ghost':
            self.normal_bg = parent['bg'] if 'bg' in parent.keys() else COLORS['background']
            self.hover_bg = COLORS['divider']
            self.fg_color = COLORS['text_primary']
            bg = self.normal_bg  # Usar fondo del padre
        else:
            self.normal_bg = bg
            self.hover_bg = kwargs.pop('activebackground', bg)
            self.fg_color = kwargs.pop('fg', 'white')

        # Si se pasa bg explícito en kwargs, sobrescribe
        if 'bg' in kwargs:
            self.normal_bg = kwargs.pop('bg')
        
        super().__init__(
            parent,
            text=text,
            command=command,
            font=FONTS['button'],
            bg=self.normal_bg,
            fg=self.fg_color,
            activebackground=self.hover_bg,
            activeforeground=self.fg_color,
            relief=tk.FLAT,
            cursor="hand2",
            padx=PADDING['medium'],
            pady=PADDING['small'],
            **kwargs
        )
        
        # Efectos hover
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        
    def _on_enter(self, e):
        self.config(bg=self.hover_bg)
        
    def _on_leave(self, e):
        self.config(bg=self.normal_bg)

class DataTable(ttk.Frame):
    """Tabla reutilizable con Treeview estilizado"""
    def __init__(self, parent, columns: List[tuple], height=15, **kwargs):
        super().__init__(parent, **kwargs)
        
        # Estilo del Treeview
        style = ttk.Style()
        style.configure(
            "Modern.Treeview",
            background=COLORS['surface'],
            foreground=COLORS['text_primary'],
            rowheight=30,
            fieldbackground=COLORS['surface'],
            font=FONTS['body']
        )
        style.configure(
            "Modern.Treeview.Heading",
            background=COLORS['background'],
            foreground=COLORS['text_primary'],
            font=FONTS['body_bold'],
            relief="flat"
        )
        style.map(
            "Modern.Treeview",
            background=[('selected', COLORS['primary_light'])],
            foreground=[('selected', 'white')]
        )
        
        # Crear Treeview
        self.tree = ttk.Treeview(
            self, 
            columns=[col[0] for col in columns], 
            show='headings', 
            height=height,
            style="Modern.Treeview"
        )
        
        # Configurar columnas
        for col_id, col_name, width in columns:
            self.tree.heading(col_id, text=col_name)
            self.tree.column(col_id, width=width, anchor='center')
        
        # Scrollbars personalizados
        vsb = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        hsb = ttk.Scrollbar(self, orient="horizontal", command=self.tree.xview)
        self.tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)
        
        # Tags para filas alternas
        self.tree.tag_configure('oddrow', background=COLORS['background'])
        self.tree.tag_configure('evenrow', background=COLORS['surface'])
    
    def insert_data(self, data: List[tuple]):
        """Inserta datos en la tabla"""
        self.clear()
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

class FormField(tk.Frame):
    """Campo de formulario estilizado con etiqueta y validación opcional"""
    def __init__(self, parent, label: str, field_type: str = "entry", placeholder: str = "", **kwargs):
        super().__init__(parent, bg=parent['bg'])
        
        # Etiqueta
        tk.Label(
            self, 
            text=label, 
            font=FONTS['body_bold'],
            bg=parent['bg'],
            fg=COLORS['text_secondary']
        ).pack(anchor='w', pady=(0, PADDING['tiny']))
        
        # Contenedor del input para borde personalizado (opcional, por ahora simple)
        self.field_type = field_type
        
        if field_type == "entry":
            self.widget = ttk.Entry(self, font=FONTS['body'], **kwargs)
        elif field_type == "password":
            self.widget = ttk.Entry(self, font=FONTS['body'], show="●", **kwargs)
        elif field_type == "text":
            self.widget = tk.Text(self, font=FONTS['body'], height=4, relief=tk.FLAT, borderwidth=1, **kwargs)
        elif field_type == "spinbox":
            self.widget = ttk.Spinbox(self, font=FONTS['body'], **kwargs)
        
        self.widget.pack(fill='x', ipady=3)
        
        # Placeholder simple logic (si es entry)
        if placeholder and field_type == "entry":
            # Implementación básica de placeholder podría ir aquí
            pass

    def get(self) -> str:
        if isinstance(self.widget, tk.Text):
            return self.widget.get("1.0", "end-1c")
        return self.widget.get()
    
    def set(self, value: str):
        if isinstance(self.widget, tk.Text):
            self.widget.delete("1.0", "end")
            self.widget.insert("1.0", value)
        else:
            self.widget.delete(0, 'end')
            self.widget.insert(0, value)
    
    def clear(self):
        if isinstance(self.widget, tk.Text):
            self.widget.delete("1.0", "end")
        else:
            self.widget.delete(0, 'end')

class SearchBar(tk.Frame):
    """Barra de búsqueda moderna"""
    def __init__(self, parent, on_search: Callable, placeholder: str = "Buscar...", **kwargs):
        super().__init__(parent, bg=parent['bg'], **kwargs)
        
        self.on_search = on_search
        self.placeholder = placeholder
        
        # Contenedor visual
        container = tk.Frame(self, bg=COLORS['surface'], padx=2, pady=2)
        container.pack(fill='x')
        
        # Entry
        self.entry = ttk.Entry(container, font=FONTS['body'], width=30)
        self.entry.pack(side='left', fill='x', expand=True, padx=(5, 5))
        
        self.entry.bind('<Return>', lambda e: self.on_search(self.entry.get()))
        
        # Botón
        btn = ModernButton(
            container, 
            text="🔍", 
            command=lambda: self.on_search(self.entry.get()),
            width=3,
            type='primary'
        )
        btn.pack(side='right')

    def get(self) -> str:
        return self.entry.get()

# Funciones de utilidad para diálogos
def show_success(message: str):
    messagebox.showinfo("Éxito", message)

def show_error(message: str):
    messagebox.showerror("Error", message)

def show_warning(message: str):
    messagebox.showwarning("Advertencia", message)

def confirm_action(message: str) -> bool:
    return messagebox.askyesno("Confirmar", message)
