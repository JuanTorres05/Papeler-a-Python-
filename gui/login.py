"""
Ventana de Login - Diseño Moderno
"""
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('..')
from utils import hash_password
from db import conectar_db
from gui.styles import COLORS, FONTS, PADDING, DIMENSIONS
from gui.widgets import ModernButton, FormField, show_error

class LoginWindow(tk.Tk):
    """Ventana de inicio de sesión moderna"""
    
    def __init__(self):
        super().__init__()
        
        self.title("Sistema de Papelería")
        self.geometry("450x600")
        self.resizable(False, False)
        self.configure(bg=COLORS['background'])
        
        # Centrar ventana
        self.center_window()
        
        # Variable para almacenar usuario autenticado
        self.authenticated_user = None
        
        self.create_widgets()
    
    def center_window(self):
        """Centra la ventana en la pantalla"""
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        """Crea los widgets de la ventana"""
        # Contenedor principal centrado
        main_container = tk.Frame(self, bg=COLORS['background'])
        main_container.pack(expand=True, fill='both', padx=PADDING['xxlarge'], pady=PADDING['xxlarge'])
        
        # Card blanca con sombra simulada (borde suave)
        card = tk.Frame(main_container, bg=COLORS['surface'], padx=PADDING['xlarge'], pady=PADDING['xlarge'])
        card.pack(expand=True, fill='both')
        
        # Logo/Icono
        tk.Label(
            card,
            text="📋",
            font=("Segoe UI Emoji", 64),
            bg=COLORS['surface'],
            fg=COLORS['primary']
        ).pack(pady=(0, PADDING['medium']))
        
        # Título
        tk.Label(
            card,
            text="Bienvenido",
            font=FONTS['title'],
            bg=COLORS['surface'],
            fg=COLORS['text_primary']
        ).pack(pady=(0, PADDING['tiny']))
        
        tk.Label(
            card,
            text="Inicia sesión para continuar",
            font=FONTS['body'],
            bg=COLORS['surface'],
            fg=COLORS['text_secondary']
        ).pack(pady=(0, PADDING['xlarge']))
        
        # Formulario
        self.username_field = FormField(card, "Usuario", placeholder="Ingresa tu usuario")
        self.username_field.pack(fill='x', pady=(0, PADDING['medium']))
        self.username_field.widget.focus()
        
        self.password_field = FormField(card, "Contraseña", field_type="password", placeholder="••••••")
        self.password_field.pack(fill='x', pady=(0, PADDING['large']))
        
        # Bind Enter key
        self.password_field.widget.bind('<Return>', lambda e: self.login())
        
        # Mensaje de error
        self.error_label = tk.Label(
            card,
            text="",
            font=FONTS['small'],
            bg=COLORS['surface'],
            fg=COLORS['error']
        )
        self.error_label.pack(pady=(0, PADDING['medium']))
        
        # Botón de login
        ModernButton(
            card,
            text="Iniciar Sesión",
            command=self.login,
            type='primary',
            width=20
        ).pack(fill='x', pady=(PADDING['medium'], PADDING['large']))
        
        # Footer
        tk.Label(
            card,
            text="v1.0.0",
            font=FONTS['small'],
            bg=COLORS['surface'],
            fg=COLORS['text_tertiary']
        ).pack(side='bottom')
    
    def login(self):
        """Valida las credenciales y abre el dashboard"""
        username = self.username_field.get().strip()
        password = self.password_field.get().strip()
        
        # Validar campos vacíos
        if not username or not password:
            self.show_error_msg("Por favor, completa todos los campos")
            return
        
        # Validar credenciales
        if self.validate_credentials(username, password):
            self.authenticated_user = username
            self.open_dashboard()
        else:
            self.show_error_msg("Usuario o contraseña incorrectos")
            self.password_field.clear()
            self.password_field.widget.focus()
    
    def validate_credentials(self, username: str, password: str) -> bool:
        """Valida las credenciales contra la base de datos"""
        try:
            conn = conectar_db()
            cursor = conn.cursor()
            cursor.execute('SELECT password, salt FROM usuarios WHERE username = ?', (username,))
            result = cursor.fetchone()
            conn.close()
            
            if result:
                stored_hash, salt = result
                hashed = hash_password(password, salt)
                return hashed == stored_hash
            
            return False
        except Exception as e:
            self.show_error_msg(f"Error de conexión: {e}")
            return False
    
    def show_error_msg(self, message: str):
        """Muestra un mensaje de error en la etiqueta"""
        self.error_label.config(text=message)
        self.after(3000, lambda: self.error_label.config(text=""))
    
    def open_dashboard(self):
        """Abre el dashboard principal"""
        self.withdraw()  # Ocultar ventana de login
        
        from gui.dashboard import Dashboard
        dashboard = Dashboard(self, self.authenticated_user)
        dashboard.protocol("WM_DELETE_WINDOW", self.on_dashboard_close)
    
    def on_dashboard_close(self):
        """Maneja el cierre del dashboard"""
        self.destroy()

if __name__ == "__main__":
    app = LoginWindow()
    app.mainloop()
