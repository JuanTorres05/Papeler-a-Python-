"""
Configuración de estilos y colores para la GUI
"""

# Colores principales - Paleta Moderna y Profesional
COLORS = {
    'primary': '#2563EB',        # Azul vibrante (Blue 600)
    'primary_dark': '#1D4ED8',   # Azul más oscuro (Blue 700)
    'primary_light': '#60A5FA',  # Azul claro (Blue 400)
    
    'secondary': '#10B981',      # Esmeralda (Emerald 500)
    'secondary_dark': '#059669', # Esmeralda oscuro (Emerald 600)
    
    'accent': '#F59E0B',         # Ámbar (Amber 500)
    'accent_hover': '#D97706',   # Ámbar oscuro (Amber 600)
    
    'error': '#EF4444',          # Rojo (Red 500)
    'error_dark': '#DC2626',     # Rojo oscuro (Red 600)
    
    'background': '#F3F4F6',     # Gris muy claro (Gray 100)
    'surface': '#FFFFFF',        # Blanco
    
    'text_primary': '#111827',   # Gris casi negro (Gray 900)
    'text_secondary': '#4B5563', # Gris medio (Gray 600)
    'text_tertiary': '#9CA3AF',  # Gris claro (Gray 400)
    
    'divider': '#E5E7EB',        # Gris borde (Gray 200)
    
    'sidebar': '#1F2937',        # Gris oscuro (Gray 800)
    'sidebar_hover': '#374151',  # Gris (Gray 700)
    'sidebar_active': '#111827', # Gris muy oscuro (Gray 900)
    
    'success': '#10B981',        # Éxito
    'warning': '#F59E0B',        # Advertencia
    'info': '#3B82F6',           # Información
}

# Fuentes - Sistema tipográfico limpio
FONTS = {
    'title': ('Segoe UI', 28, 'bold'),
    'subtitle': ('Segoe UI', 20, 'bold'),
    'heading': ('Segoe UI', 16, 'bold'),
    'subheading': ('Segoe UI', 14, 'bold'),
    'body': ('Segoe UI', 11),
    'body_bold': ('Segoe UI', 11, 'bold'),
    'small': ('Segoe UI', 9),
    'button': ('Segoe UI', 11, 'bold'),
    'button_large': ('Segoe UI', 12, 'bold'),
    'number': ('Segoe UI', 36, 'bold'),
    'mono': ('Consolas', 10),
    'icon': ('Segoe UI Emoji', 14),
}

# Espaciado y Dimensiones
PADDING = {
    'tiny': 4,
    'small': 8,
    'medium': 16,
    'large': 24,
    'xlarge': 32,
    'xxlarge': 48,
}

DIMENSIONS = {
    'sidebar_width': 250,
    'header_height': 70,
    'button_height': 40,
    'input_height': 35,
    'radius': 8,  # Radio de borde simulado (donde sea posible)
}
