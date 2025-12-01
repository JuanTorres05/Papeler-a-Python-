"""
Sistema de Papelería - Interfaz Gráfica
Punto de entrada para la versión GUI con Tkinter
"""
import sys
import os

# Asegurar que el directorio actual esté en el path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gui.login import LoginWindow
from db import crear_tablas

def main():
    """Función principal"""
    # Asegurar que las tablas existan
    crear_tablas()
    
    # Iniciar aplicación
    app = LoginWindow()
    app.mainloop()

if __name__ == "__main__":
    main()
