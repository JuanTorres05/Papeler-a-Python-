import sys
import os

# Listar todos los archivos Python en el directorio raíz
root_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
print("Archivos Python en el proyecto:")
for root, dirs, files in os.walk(root_dir):
    # Ignorar __pycache__
    if '__pycache__' in root:
        continue
    for file in files:
        if file.endswith('.py'):
            rel_path = os.path.relpath(os.path.join(root, file), root_dir)
            print(f"  - {rel_path}")
