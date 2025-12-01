"""
Módulo de Internet GUI
"""
import tkinter as tk
from tkinter import ttk
from datetime import datetime
import sys
sys.path.append('..')
from gui.widgets import DataTable, ModernButton, FormField, show_success, show_error, confirm_action
from internet import iniciar_sesion, finalizar_sesion
from db import conectar_db

class InternetModule(tk.Frame):
    """Módulo de gestión de sesiones de internet"""
    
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
            text="🌐 Sesiones de Internet",
            font=("Segoe UI", 20, "bold"),
            bg="white"
        ).pack(side='left')
        
        ModernButton(
            title_frame,
            text="+ Nueva Sesión",
            command=self.show_new_session_dialog
        ).pack(side='right')
        
        # Tabs
        notebook = ttk.Notebook(self)
        notebook.pack(fill='both', expand=True)
        
        # Tab: Sesiones Activas
        active_tab = tk.Frame(notebook, bg="white")
        notebook.add(active_tab, text="Sesiones Activas")
        
        self.create_active_tab(active_tab)
        
        # Tab: Historial
        history_tab = tk.Frame(notebook, bg="white")
        notebook.add(history_tab, text="Historial")
        
        self.create_history_tab(history_tab)
    
    def create_active_tab(self, parent):
        """Crea el tab de sesiones activas"""
        # Tabla de sesiones activas
        columns = [
            ('id', 'ID', 60),
            ('estacion', 'Estación', 150),
            ('inicio', 'Hora Inicio', 200),
            ('duracion', 'Duración', 150)
        ]
        
        self.active_table = DataTable(parent, columns)
        self.active_table.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Botones
        btn_frame = tk.Frame(parent, bg="white")
        btn_frame.pack(fill='x', padx=20, pady=(0, 20))
        
        ModernButton(
            btn_frame,
            text="⏹️ Finalizar Sesión",
            command=self.finalize_session,
            bg="#f44336"
        ).pack(side='left', padx=(0, 10))
        
        ModernButton(
            btn_frame,
            text="🔄 Actualizar",
            command=self.load_active_sessions,
            bg="#4CAF50"
        ).pack(side='left')
    
    def create_history_tab(self, parent):
        """Crea el tab de historial"""
        # Tabla de historial
        columns = [
            ('id', 'ID', 50),
            ('estacion', 'Estación', 120),
            ('inicio', 'Inicio', 150),
            ('fin', 'Fin', 150),
            ('costo', 'Costo', 100)
        ]
        
        self.history_table = DataTable(parent, columns)
        self.history_table.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Botón actualizar
        ModernButton(
            parent,
            text="🔄 Actualizar",
            command=self.load_history,
            bg="#4CAF50"
        ).pack(padx=20, pady=(0, 20))
    
    def load_data(self):
        """Carga todos los datos"""
        self.load_active_sessions()
        self.load_history()
    
    def load_active_sessions(self):
        """Carga sesiones activas"""
        try:
            conn = conectar_db()
            cursor = conn.cursor()
            cursor.execute('SELECT id, estacion, inicio FROM sesiones_internet WHERE fin IS NULL ORDER BY inicio DESC')
            sesiones = cursor.fetchall()
            conn.close()
            
            # Calcular duración
            now = datetime.now()
            data = []
            for sid, estacion, inicio_str in sesiones:
                inicio = datetime.strptime(inicio_str, '%Y-%m-%d %H:%M:%S')
                duracion = now - inicio
                horas = int(duracion.total_seconds() // 3600)
                minutos = int((duracion.total_seconds() % 3600) // 60)
                duracion_str = f"{horas}h {minutos}m"
                data.append((sid, estacion, inicio_str, duracion_str))
            
            self.active_table.insert_data(data)
        except Exception as e:
            show_error(f"Error al cargar sesiones activas: {e}")
    
    def load_history(self):
        """Carga historial de sesiones"""
        try:
            conn = conectar_db()
            cursor = conn.cursor()
            cursor.execute('SELECT id, estacion, inicio, fin, costo FROM sesiones_internet WHERE fin IS NOT NULL ORDER BY fin DESC LIMIT 50')
            sesiones = cursor.fetchall()
            conn.close()
            
            # Formatear costos
            data = [(sid, est, ini, fin, f"${costo:.2f}" if costo else "N/A") 
                   for sid, est, ini, fin, costo in sesiones]
            
            self.history_table.insert_data(data)
        except Exception as e:
            show_error(f"Error al cargar historial: {e}")
    
    def show_new_session_dialog(self):
        """Muestra diálogo para nueva sesión"""
        dialog = tk.Toplevel(self)
        dialog.title("Nueva Sesión de Internet")
        dialog.geometry("350x200")
        dialog.resizable(False, False)
        dialog.transient(self)
        dialog.grab_set()
        
        # Centrar
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - 175
        y = (dialog.winfo_screenheight() // 2) - 100
        dialog.geometry(f'350x200+{x}+{y}')
        
        # Formulario
        form_frame = tk.Frame(dialog, bg="white")
        form_frame.pack(fill='both', expand=True, padx=30, pady=30)
        
        tk.Label(
            form_frame,
            text="Iniciar Sesión",
            font=("Segoe UI", 14, "bold"),
            bg="white"
        ).pack(pady=(0, 20))
        
        estacion_field = FormField(form_frame, "Nombre de la estación (ej. PC1):")
        estacion_field.pack(fill='x')
        
        def start():
            estacion = estacion_field.get().strip()
            if not estacion:
                show_error("El nombre de la estación no puede estar vacío")
                return
            
            sesion_id = iniciar_sesion(estacion)
            if sesion_id:
                show_success(f"Sesión iniciada en '{estacion}'\nID: {sesion_id}")
                dialog.destroy()
                self.load_active_sessions()
        
        ModernButton(form_frame, text="Iniciar", command=start).pack(fill='x', pady=(20, 0))
    
    def finalize_session(self):
        """Finaliza la sesión seleccionada"""
        selected = self.active_table.get_selected()
        if not selected:
            show_error("Por favor, selecciona una sesión activa")
            return
        
        sesion_id = selected[0]
        estacion = selected[1]
        
        if confirm_action(f"¿Finalizar sesión en '{estacion}'?"):
            costo = finalizar_sesion(sesion_id)
            if costo is not None:
                show_success(f"Sesión finalizada\nCosto: ${costo:.2f}")
                self.load_data()
