"""
Ventana de Login
"""
import tkinter as tk
from tkinter import ttk
import sys
sys.path.append('..')
from utils import hash_password
from db import conectar_db

class LoginWindow(tk.Tk):
    """Ventana de inicio de sesión"""
    
    def __init__(self):
        super().__init__()
        
        self.title("Sistema de Papelería - Login")
        self.geometry("400x500")
        self.resizable(False, False)
        self.configure(bg="#f5f5f5")
        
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
        # Frame principal
        main_frame = tk.Frame(self, bg="#f5f5f5")
        main_frame.pack(expand=True, fill='both', padx=40, pady=40)
        
        # Logo/Título
        title_frame = tk.Frame(main_frame, bg="#2196F3", height=100)
        title_frame.pack(fill='x', pady=(0, 30))
        
        tk.Label(
            title_frame,
            text="📋",
            font=("Segoe UI", 40),
            bg="#2196F3",
            fg="white"
        ).pack(pady=(10, 0))
        
        tk.Label(
            title_frame,
            text="Sistema de Papelería",
            font=("Segoe UI", 16, "bold"),
            bg="#2196F3",
            fg="white"
        ).pack(pady=(0, 10))
        
        # Formulario
        form_frame = tk.Frame(main_frame, bg="#f5f5f5")
        form_frame.pack(fill='both', expand=True)
        
        # Usuario
        tk.Label(
            form_frame,
            text="Usuario",
            font=("Segoe UI", 11),
            bg="#f5f5f5"
        ).pack(anchor='w', pady=(10, 5))
        
        self.username_entry = ttk.Entry(form_frame, font=("Segoe UI", 11))
        self.username_entry.pack(fill='x', ipady=8)
        self.username_entry.focus()
        
        # Contraseña
        tk.Label(
            form_frame,
            text="Contraseña",
            font=("Segoe UI", 11),
            bg="#f5f5f5"
        ).pack(anchor='w', pady=(20, 5))
        
        self.password_entry = ttk.Entry(form_frame, font=("Segoe UI", 11), show="●")
        self.password_entry.pack(fill='x', ipady=8)
        
        # Bind Enter key
        self.password_entry.bind('<Return>', lambda e: self.login())
        
        # Mensaje de error
        self.error_label = tk.Label(
            form_frame,
            text="",
            font=("Segoe UI", 9),
            bg="#f5f5f5",
            fg="#f44336"
        )
        self.error_label.pack(pady=(10, 0))
        
        # Botón de login
        login_btn = tk.Button(
            form_frame,
            text="Iniciar Sesión",
            font=("Segoe UI", 12, "bold"),
            bg="#2196F3",
            fg="white",
            activebackground="#1976D2",
            activeforeground="white",
            relief=tk.FLAT,
            cursor="hand2",
            command=self.login
        )
        login_btn.pack(fill='x', ipady=12, pady=(30, 10))
        
        # Efectos hover
        login_btn.bind("<Enter>", lambda e: login_btn.config(bg="#1976D2"))
        login_btn.bind("<Leave>", lambda e: login_btn.config(bg="#2196F3"))
        
        # Versión
        tk.Label(
            form_frame,
            text="v1.0.0",
            font=("Segoe UI", 8),
            bg="#f5f5f5",
            fg="#999"
        ).pack(side='bottom', pady=(20, 0))
    
    def login(self):
        """Valida las credenciales y abre el dashboard"""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()
        
        # Validar campos vacíos
        if not username or not password:
            self.show_error("Por favor, completa todos los campos")
            return
        
        # Validar credenciales
        if self.validate_credentials(username, password):
            self.authenticated_user = username
            self.open_dashboard()
        else:
            self.show_error("Usuario o contraseña incorrectos")
            self.password_entry.delete(0, 'end')
            self.password_entry.focus()
    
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
            self.show_error(f"Error al validar credenciales: {e}")
            return False
    
    def show_error(self, message: str):
        """Muestra un mensaje de error"""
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
