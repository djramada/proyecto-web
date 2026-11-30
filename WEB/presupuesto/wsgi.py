import os
import sys

# Obtener la ruta absoluta del directorio donde está este archivo
current_dir = os.path.dirname(os.path.abspath(__file__))

# Agregar el directorio al sys.path
sys.path.insert(0, current_dir)

# Importar la aplicación desde app.py
from app import application
