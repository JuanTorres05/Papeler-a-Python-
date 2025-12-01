# 📋 Sistema de Administración de Papelería

Sistema completo de gestión para papelerías con **interfaz de línea de comandos (CLI)** e **interfaz gráfica (GUI)** que incluye control de inventario, registro de ventas, administración de sesiones de internet y reportes detallados.

## 🎨 Versiones Disponibles

### 🖥️ Interfaz Gráfica (GUI) - **RECOMENDADO**
```bash
python main_gui.py
```
- ✨ Interfaz moderna y profesional con Tkinter
- 🎯 Optimizada para uso en punto de venta
- 📊 Visualización de datos en tablas
- 🔍 Búsqueda en tiempo real
- ⌨️ Atajos de teclado (Enter, F12)

### 💻 Interfaz de Línea de Comandos (CLI)
```bash
python main.py
```
- Terminal tradicional
- Ideal para usuarios avanzados
- Menor consumo de recursos

## 🚀 Características

- ✅ **Gestión de Inventario**: Agregar, editar, eliminar y buscar productos
- ✅ **Control de Ventas**: Sistema de carrito de compras con cálculo automático
- ✅ **Sesiones de Internet**: Control de tiempo y cálculo automático de costos
- ✅ **Reportes Detallados**: Estadísticas de inventario, ventas diarias e ingresos
- ✅ **Sistema de Usuarios**: Autenticación segura con contraseñas hasheadas + salt
- ✅ **Alertas de Stock**: Notificaciones automáticas de productos con stock bajo
- ✅ **Transacciones Atómicas**: Garantiza integridad de datos en las ventas
- ✅ **Diseño Profesional**: Interfaz moderna siguiendo Material Design

## 📦 Requisitos

- Python 3.7 o superior
- SQLite3 (incluido con Python)

## 🔧 Instalación

1. **Clona el repositorio:**
```bash
git clone https://github.com/TU_USUARIO/sistema-papeleria.git
cd sistema-papeleria
```

2. **Instala las dependencias:**
```bash
pip install -r requirements.txt
```

3. **Inicializa la base de datos:**
```bash
python inicializar.py
```

4. **Inicia el sistema:**
```bash
python main.py
```

## 🔑 Credenciales por Defecto

- **Usuario:** `admin`
- **Contraseña:** `admin123`

> ⚠️ **Importante:** Cambia la contraseña después del primer inicio de sesión usando la opción 11 del menú.

## 📖 Uso

### Menú Principal

```
1.  Agregar producto          - Añade nuevos productos al inventario
2.  Ver inventario            - Muestra todos los productos con alertas de stock
3.  Buscar producto           - Busca productos por nombre
4.  Editar producto           - Modifica precio, nombre o stock
5.  Eliminar producto         - Elimina productos (con validación de integridad)
6.  Registrar venta           - Registra ventas con múltiples productos
7.  Iniciar sesión internet   - Inicia control de tiempo de internet
8.  Finalizar sesión internet - Finaliza sesión y calcula costo
9.  Ver sesiones activas      - Muestra sesiones de internet en curso
10. Ver reportes              - Reportes del día con estadísticas
11. Registrar nuevo usuario   - Crea nuevos usuarios del sistema
12. Salir                     - Cierra el sistema
```

## 🗂️ Estructura del Proyecto

```
sistema-papeleria/
│
├── main.py              # Punto de entrada del sistema
├── db.py                # Configuración de base de datos
├── config.py            # Constantes configurables
├── utils.py             # Utilidades (login, reportes)
├── inventario.py        # Gestión de inventario
├── ventas.py            # Registro de ventas
├── internet.py          # Control de sesiones de internet
├── inicializar.py       # Script de inicialización
├── requirements.txt     # Dependencias del proyecto
├── README.md            # Este archivo
└── .gitignore          # Archivos ignorados por Git
```

## ⚙️ Configuración

Puedes modificar las constantes en `config.py`:

```python
STOCK_MINIMO_ALERTA = 5           # Umbral para alertas de stock bajo
PRECIO_POR_HORA_INTERNET = 5.0    # Precio por hora de internet
SALT_LENGTH = 32                   # Longitud del salt para contraseñas
```

## 🔒 Seguridad

- Contraseñas hasheadas con SHA-256 + salt único por usuario
- Validación de integridad referencial en la base de datos
- Transacciones atómicas con rollback automático
- Validación exhaustiva de entradas del usuario

## 🗄️ Base de Datos

El sistema utiliza SQLite con las siguientes tablas:

- **productos**: Inventario de productos
- **ventas**: Registro de ventas realizadas
- **detalles_ventas**: Items de cada venta
- **sesiones_internet**: Control de sesiones de internet
- **usuarios**: Usuarios del sistema con autenticación

## 🐛 Solución de Problemas

### Error: "No module named 'tabulate'"
```bash
pip install tabulate
```

### Error: "Database is locked"
- Cierra todas las instancias del programa
- Verifica que no haya otros procesos usando la base de datos

### Reiniciar la base de datos
```bash
# Elimina la base de datos existente
del papeleria.db  # Windows
rm papeleria.db   # Linux/Mac

# Reinicializa
python inicializar.py
```

## 📊 Características Técnicas

- **Transacciones ACID**: Garantiza consistencia de datos
- **Foreign Keys**: Integridad referencial habilitada
- **Constraints**: Validaciones a nivel de base de datos
- **Error Handling**: Manejo robusto de excepciones
- **Input Validation**: Validación exhaustiva de entradas

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👤 Autor

Tu Nombre - [@tu_usuario](https://github.com/tu_usuario)

## 🙏 Agradecimientos

- Desarrollado como sistema de gestión para pequeños negocios
- Diseñado con enfoque en simplicidad y robustez

---

**¿Preguntas o sugerencias?** Abre un issue en GitHub o contacta al autor.
