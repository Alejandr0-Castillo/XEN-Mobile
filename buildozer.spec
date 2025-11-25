[app]
# Título de la aplicación
title = Xen Gym Tracker

# Nombre del paquete
package.name = xengym

# Dominio del paquete (usado para Android/iOS)
package.domain = com.xen

# Directorio fuente
source.dir = .

# Incluir extensiones
source.include_exts = py,png,jpg,kv,atlas,json

# Versión
version = 1.0

# Requisitos de la aplicación
requirements = python3,kivy==2.3.0,pillow

# Orientación soportada
orientation = portrait

# Ícono de la aplicación
#icon.filename = %(source.dir)s/assets/images/icon.png

# Splash screen
#presplash.filename = %(source.dir)s/assets/images/presplash.png

# Android específico
[buildozer]
# Nivel de log (0 = solo errores, 1 = info, 2 = debug)
log_level = 2

# Mostrar warnings
warn_on_root = 1






