"""
Dashboard Principal
"""
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('..')

class Dashboard(tk.Toplevel):
    """Dashboard principal del sistema"""
    
    def __init__(self, parent, username: str):
        super().__init__(parent)
        
        self.parent = parent
        self.username = username
        
        self.title("Sistema de Papelería - Dashboard")
        self.geometry("1000x700")
        self.configure(bg="#f5f5f5")
        
        # Centrar ventana
        self.center_window()
        
        # Contenedor del módulo actual
        self.current_module = None
        
        self.create_widgets()
    
    def center_window(self):
        """Centra la ventana en la pantalla"""
        self.update_idletasks()
        width = 1000
        height = 700
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Crea los widgets del dashboard"""
        # Header
        header = tk.Frame(self, bg="#2196F3", height=80)
        header.pack(fill='x')
        header.pack_propagate(False)
        
        tk.Label(
            header,
            text="📋 Sistema de Papelería",
            font=("Segoe UI", 18, "bold"),
            bg="#2196F3",
            fg="white"
        ).pack(side='left', padx=20, pady=20)
        
        # Usuario actual
        user_frame = tk.Frame(header, bg="#2196F3")
        user_frame.pack(side='right', padx=20)
        
        tk.Label(
            user_frame,
            text=f"👤 {self.username}",
            font=("Segoe UI", 11),
            bg="#2196F3",
            fg="white"
        ).pack(side='left', padx=(0, 15))
        
        logout_btn = tk.Button(
            user_frame,
            text="Cerrar Sesión",
            font=("Segoe UI", 9),
            bg="#f44336",
            fg="white",
            activebackground="#d32f2f",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.logout
        )
        logout_btn.pack(side='left')
        
        # Container principal
        container = tk.Frame(self, bg="#f5f5f5")
        container.pack(fill='both', expand=True)
        
        # Sidebar
        sidebar = tk.Frame(container, bg="#263238", width=200)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)
        
        # Botones del menú
        menu_buttons = [
            ("📦 Inventario", self.show_inventario),
            ("💰 Ventas", self.show_ventas),
            ("🌐 Internet", self.show_internet),
            ("📊 Reportes", self.show_reportes),
            ("👥 Usuarios", self.show_usuarios),
        ]
        
        for text, command in menu_buttons:
            btn = tk.Button(
                sidebar,
                text=text,
                font=("Segoe UI", 11),
                bg="#263238",
                fg="white",
                activebackground="#37474F",
                activeforeground="white",
                relief=tk.FLAT,
                cursor="hand2",
                anchor='w',
                padx=20,
                pady=15,
                command=command
            )
            btn.pack(fill='x')
            
            # Efectos hover
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#37474F"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#263238"))
        
        # Área de contenido
        self.content_frame = tk.Frame(container, bg="white")
        self.content_frame.pack(side='left', fill='both', expand=True, padx=20, pady=20)
        
        # Mostrar bienvenida por defecto
        self.show_welcome()
    
    def clear_content(self):
        """Limpia el área de contenido"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        if self.current_module:
            self.current_module = None
    
    def show_welcome(self):
        """Muestra pantalla de bienvenida"""
        self.clear_content()
        
        welcome_frame = tk.Frame(self.content_frame, bg="white")
        welcome_frame.pack(expand=True)
        
        tk.Label(
            welcome_frame,
            text="¡Bienvenido al Sistema de Papelería!",
            font=("Segoe UI", 24, "bold"),
            bg="white",
            fg="#333"
        ).pack(pady=(0, 20))
        
        tk.Label(
            welcome_frame,
            text=f"Usuario: {self.username}",
            font=("Segoe UI", 14),
            bg="white",
            fg="#666"
        ).pack(pady=(0, 40))
        
        tk.Label(
            welcome_frame,
            text="Selecciona una opción del menú lateral para comenzar",
            font=("Segoe UI", 12),
            bg="white",
            fg="#999"
        ).pack()
    
    def show_inventario(self):
        """Muestra el módulo de inventario"""
        self.clear_content()
        from gui.inventario_gui import InventarioModule
        self.current_module = InventarioModule(self.content_frame)
        self.current_module.pack(fill='both', expand=True)
    
    def show_ventas(self):
        """Muestra el módulo de ventas"""
        self.clear_content()
        from gui.ventas_gui import VentasModule
        self.current_module = VentasModule(self.content_frame)
        self.current_module.pack(fill='both', expand=True)
    
    def show_internet(self):
        """Muestra el módulo de internet"""
        self.clear_content()
        from gui.internet_gui import InternetModule
        self.current_module = InternetModule(self.content_frame)
        self.current_module.pack(fill='both', expand=True)
    
    def show_reportes(self):
        """Muestra el módulo de reportes"""
        self.clear_content()
        from gui.reportes_gui import ReportesModule
        self.current_module = ReportesModule(self.content_frame)
        self.current_module.pack(fill='both', expand=True)
    
    def show_usuarios(self):
        """Muestra el módulo de usuarios"""
        self.clear_content()
        
        # Por ahora, mostrar mensaje simple
        tk.Label(
            self.content_frame,
            text="Módulo de Usuarios",
            font=("Segoe UI", 20, "bold"),
            bg="white"
        ).pack(pady=20)
        
        tk.Label(
            self.content_frame,
            text="Funcionalidad en desarrollo...",
            font=("Segoe UI", 12),
            bg="white",
            fg="#666"
        ).pack()
    
    def logout(self):
        """Cierra sesión y vuelve al login"""
        self.destroy()
        self.parent.deiconify()
        self.parent.username_entry.delete(0, 'end')
        self.parent.password_entry.delete(0, 'end')
        self.parent.username_entry.focus()
