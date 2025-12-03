"""
Dashboard Principal - Diseño Moderno
"""
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('..')
from gui.styles import COLORS, FONTS, PADDING, DIMENSIONS
from gui.widgets import ModernButton

class Dashboard(tk.Toplevel):
    """Dashboard principal del sistema"""
    
    def __init__(self, parent, username: str):
        super().__init__(parent)
        
        self.parent = parent
        self.username = username
        
        self.title("Sistema de Papelería - Dashboard")
        self.geometry("1200x800")
        self.configure(bg=COLORS['background'])
        
        # Centrar ventana
        self.center_window()
        
        # Contenedor del módulo actual
        self.current_module = None
        
        self.create_widgets()
    
    def center_window(self):
        """Centra la ventana en la pantalla"""
        self.update_idletasks()
        width = 1200
        height = 800
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Crea los widgets del dashboard"""
        # --- Sidebar ---
        sidebar = tk.Frame(self, bg=COLORS['sidebar'], width=DIMENSIONS['sidebar_width'])
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)
        
        # Logo en Sidebar
        logo_frame = tk.Frame(sidebar, bg=COLORS['sidebar'], height=80)
        logo_frame.pack(fill='x', pady=(PADDING['large'], PADDING['xlarge']))
        
        tk.Label(
            logo_frame,
            text="📋",
            font=("Segoe UI Emoji", 32),
            bg=COLORS['sidebar'],
            fg='white'
        ).pack()
        
        tk.Label(
            logo_frame,
            text="PAPELERÍA",
            font=FONTS['heading'],
            bg=COLORS['sidebar'],
            fg='white'
        ).pack(pady=(PADDING['small'], 0))
        
        # Menú de navegación
        self.menu_buttons = {}
        menu_items = [
            ("📦", "Inventario", self.show_inventario),
            ("💰", "Ventas", self.show_ventas),
            ("🌐", "Internet", self.show_internet),
            ("📊", "Reportes", self.show_reportes),
            ("👥", "Usuarios", self.show_usuarios),
        ]
        
        for icon, text, command in menu_items:
            btn_frame = tk.Frame(sidebar, bg=COLORS['sidebar'])
            btn_frame.pack(fill='x', pady=2)
            
            btn = tk.Button(
                btn_frame,
                text=f"  {icon}   {text}",
                font=FONTS['body'],
                bg=COLORS['sidebar'],
                fg=COLORS['text_tertiary'],
                activebackground=COLORS['sidebar_hover'],
                activeforeground='white',
                relief=tk.FLAT,
                cursor="hand2",
                anchor='w',
                padx=PADDING['large'],
                pady=12,
                command=lambda c=command, t=text: self.handle_menu_click(c, t)
            )
            btn.pack(fill='x')
            
            # Efectos hover
            btn.bind("<Enter>", lambda e, b=btn: self.on_menu_hover(b, True))
            btn.bind("<Leave>", lambda e, b=btn: self.on_menu_hover(b, False))
            
            self.menu_buttons[text] = btn
            
        # User Profile en Sidebar (Bottom)
        profile_frame = tk.Frame(sidebar, bg=COLORS['sidebar_active'], height=80)
        profile_frame.pack(side='bottom', fill='x')
        
        tk.Label(
            profile_frame,
            text=f"👤 {self.username}",
            font=FONTS['body_bold'],
            bg=COLORS['sidebar_active'],
            fg='white'
        ).pack(side='left', padx=PADDING['medium'])
        
        tk.Button(
            profile_frame,
            text="⏻",
            font=FONTS['heading'],
            bg=COLORS['sidebar_active'],
            fg=COLORS['error'],
            activebackground=COLORS['sidebar_active'],
            activeforeground=COLORS['error_dark'],
            relief=tk.FLAT,
            cursor="hand2",
            command=self.logout
        ).pack(side='right', padx=PADDING['medium'])

        # --- Main Content Area ---
        main_area = tk.Frame(self, bg=COLORS['background'])
        main_area.pack(side='right', fill='both', expand=True)
        
        # Header Superior
        self.header = tk.Frame(main_area, bg=COLORS['surface'], height=60)
        self.header.pack(fill='x', padx=PADDING['large'], pady=PADDING['large'])
        self.header.pack_propagate(False)
        
        self.header_title = tk.Label(
            self.header,
            text="Inicio",
            font=FONTS['subtitle'],
            bg=COLORS['surface'],
            fg=COLORS['text_primary']
        )
        self.header_title.pack(side='left', padx=PADDING['large'], pady=PADDING['medium'])
        
        # Área de contenido dinámico
        self.content_frame = tk.Frame(main_area, bg=COLORS['background'])
        self.content_frame.pack(fill='both', expand=True, padx=PADDING['large'], pady=(0, PADDING['large']))
        
        # Mostrar bienvenida por defecto
        self.show_welcome()
    
    def on_menu_hover(self, btn, hovering):
        if btn['bg'] != COLORS['primary']: # No cambiar si está activo
            btn.config(bg=COLORS['sidebar_hover'] if hovering else COLORS['sidebar'])
            btn.config(fg='white' if hovering else COLORS['text_tertiary'])
            
    def handle_menu_click(self, command, text):
        # Reset all buttons
        for btn in self.menu_buttons.values():
            btn.config(bg=COLORS['sidebar'], fg=COLORS['text_tertiary'])
        
        # Highlight active
        self.menu_buttons[text].config(bg=COLORS['primary'], fg='white')
        
        # Update header
        self.header_title.config(text=text)
        
        # Execute command
        command()
    
    def clear_content(self):
        """Limpia el área de contenido"""
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        
        if self.current_module:
            self.current_module = None
    
    def show_welcome(self):
        """Muestra pantalla de bienvenida"""
        self.clear_content()
        self.header_title.config(text="Inicio")
        
        welcome_frame = tk.Frame(self.content_frame, bg=COLORS['background'])
        welcome_frame.pack(expand=True)
        
        tk.Label(
            welcome_frame,
            text=f"¡Hola, {self.username}!",
            font=FONTS['title'],
            bg=COLORS['background'],
            fg=COLORS['text_primary']
        ).pack(pady=(0, PADDING['medium']))
        
        tk.Label(
            welcome_frame,
            text="Selecciona una opción del menú para comenzar a trabajar.",
            font=FONTS['subheading'],
            bg=COLORS['background'],
            fg=COLORS['text_secondary']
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
        
        tk.Label(
            self.content_frame,
            text="Módulo de Usuarios",
            font=FONTS['title'],
            bg=COLORS['background'],
            fg=COLORS['text_primary']
        ).pack(pady=PADDING['xlarge'])
        
        tk.Label(
            self.content_frame,
            text="Funcionalidad en desarrollo...",
            font=FONTS['body'],
            bg=COLORS['background'],
            fg=COLORS['text_secondary']
        ).pack()
    
    def logout(self):
        """Cierra sesión y vuelve al login"""
        self.destroy()
        self.parent.deiconify()
        self.parent.username_field.clear()
        self.parent.password_field.clear()
        self.parent.username_field.widget.focus()
