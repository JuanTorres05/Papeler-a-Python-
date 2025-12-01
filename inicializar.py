# -*- coding: utf-8 -*-
"""
Script de inicialización de la base de datos
Ejecuta este archivo para crear la base de datos y el usuario administrador inicial
"""
import sys
import os

# Configurar encoding para Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

from db import crear_tablas
from utils import registrar_usuario

def inicializar_sistema():
    """Inicializa la base de datos y crea el usuario administrador."""
    print("="*60)
    print("INICIALIZACION DEL SISTEMA DE PAPELERIA")
    print("="*60)
    
    # Crear tablas
    print("\n[1/2] Creando tablas de la base de datos...")
    crear_tablas()
    
    # Crear usuario administrador
    print("\n[2/2] Creando usuario administrador...")
    print("\nPor favor, configura las credenciales del administrador:")
    
    username = input("Nombre de usuario (por defecto 'admin'): ").strip()
    if not username:
        username = "admin"
    
    password = input("Contraseña (por defecto 'admin123'): ").strip()
    if not password:
        password = "admin123"
    
    if registrar_usuario(username, password):
        print("\n" + "="*60)
        print("SISTEMA INICIALIZADO CORRECTAMENTE")
        print("="*60)
        print(f"\nCredenciales de acceso:")
        print(f"  Usuario: {username}")
        print(f"  Contraseña: {password}")
        print("\nPuedes ejecutar 'python main.py' para iniciar el sistema.")
        print("\nIMPORTANTE: Cambia la contraseña desde el menu una vez que inicies sesion.")
        print("="*60)
    else:
        print("\nEl usuario ya existe. Puedes usar las credenciales existentes.")

if __name__ == "__main__":
    try:
        inicializar_sistema()
    except KeyboardInterrupt:
        print("\n\nInicializacion cancelada.")
    except Exception as e:
        print(f"\nError durante la inicializacion: {e}")
        print("Por favor, verifica que todos los archivos esten en su lugar.")
