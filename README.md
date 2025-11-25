# Xen - Gym Tracker 💪

Aplicación móvil profesional para seguimiento de rutinas de ejercicio y alimentación, desarrollada con Python y Kivy.

## 🎨 Características

### Diseño Moderno
- ✨ Interfaz moderna con animaciones suaves
- 🎨 Paleta de colores personalizada (Crema, Morado, Rosa)
- 📱 Optimizado para dispositivos móviles (360x640)
- 🔄 Transiciones fluidas entre pantallas

### Funcionalidades

#### 🔐 Autenticación
- Registro de nuevos usuarios
- Inicio de sesión seguro
- Gestión de sesiones

#### 💪 Gestión de Rutinas
- Agregar ejercicios con series, repeticiones y peso
- Visualizar rutinas guardadas
- Eliminar ejercicios completados

#### 🍎 Registro de Alimentación
- Registrar alimentos con calorías y macros
- Contador de calorías diarias
- Seguimiento de proteínas

#### 👤 Perfil de Usuario
- Datos personales (edad, altura, peso)
- Cálculo automático de IMC
- Objetivos fitness

#### 📚 Tips y Consejos
- Tips de alimentación saludable
- Consejos de entrenamiento
- Pantalla de bienvenida informativa

### 🎯 Características Técnicas

#### Arquitectura
- **Patrón Singleton**: Gestión centralizada de temas y colores
- **Patrón Factory**: Creación consistente de widgets
- **Patrón Component**: Componentes UI reutilizables
- **Separación de responsabilidades**: Módulos bien organizados

#### Componentes Personalizados
- `ModernTextInput`: Inputs con bordes redondeados y animaciones
- `ModernButton`: Botones con efectos hover y múltiples estilos
- `ModernLabel`: Labels tipográficamente consistentes
- `ExpandableSidebar`: Menú lateral colapsable con iconos

#### Gestión de Datos
- Persistencia en JSON
- CRUD completo para rutinas y alimentación
- Sistema de usuarios múltiples

## 📦 Instalación

### Requisitos Previos
- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar el repositorio**
```bash
git clone <url-del-repositorio>
cd xen-mobile
```

2. **Crear entorno virtual (recomendado)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

4. **Ejecutar la aplicación**
```bash
python main.py
```

## 🏗️ Estructura del Proyecto

```
xen-mobile/
├── assets/                 # Recursos multimedia
│   └── images/            # Imágenes (xenimaglogin.png)
├── data/                  # Capa de datos
│   ├── database.py        # Gestor de datos
│   └── models.py          # Modelos de datos
├── screens/               # Pantallas de la aplicación
│   ├── components/        # Componentes UI reutilizables
│   │   └── sidebar.py     # Sidebar expandible
│   ├── modules/           # Módulos funcionales
│   │   ├── bienvenida_module.py
│   │   ├── rutina_module.py
│   │   ├── alimentacion_module.py
│   │   └── perfil_module.py
│   ├── base_screen.py     # Pantalla base
│   ├── login_screen.py    # Pantalla de login
│   ├── register_screen.py # Pantalla de registro
│   └── main_screen.py     # Pantalla principal
├── utils/                 # Utilidades
│   ├── theme.py          # Sistema de colores y configuración
│   ├── widgets.py        # Widgets personalizados
│   ├── icons.py          # Gestor de iconos
│   ├── helpers.py        # Funciones auxiliares
│   └── validators.py     # Validadores de datos
├── tests/                # Tests automatizados
├── main.py              # Punto de entrada
├── requirements.txt     # Dependencias
└── README.md           # Este archivo
```

## 🎨 Paleta de Colores

- **Principal**: Blanco Crema (#FFF8E7)
- **Secundario**: Morado (#8B5CF6)
- **Terciario**: Rosa Oscuro (#BE185D)
- **Acentos**: Morado Claro, Rosa Medio

## 🔧 Configuración

### Tamaño de Ventana
El tamaño está configurado para simular un dispositivo móvil popular:
- **Ancho**: 360px
- **Alto**: 640px

Para cambiar el tamaño, edita `utils/theme.py`:
```python
class AppConfig:
    WINDOW_WIDTH = 360
    WINDOW_HEIGHT = 640
```

### Colores Personalizados
Los colores se gestionan centralizadamente en `utils/theme.py`:
```python
class Theme:
    CREAM_WHITE = (0.99, 0.97, 0.91, 1)
    PURPLE = (0.55, 0.36, 0.96, 1)
    PINK_DARK = (0.75, 0.09, 0.36, 1)
```

## 🧪 Tests

Ejecutar los tests:
```bash
pytest tests/
```

Con cobertura:
```bash
pytest --cov=. tests/
```

## 📱 Despliegue Móvil

### Android (con Buildozer)

1. Instalar Buildozer:
```bash
pip install buildozer
```

2. Inicializar configuración:
```bash
buildozer init
```

3. Compilar APK:
```bash
buildozer -v android debug
```

### iOS (con Kivy iOS)

1. Instalar kivy-ios:
```bash
pip install kivy-ios
```

2. Seguir la documentación oficial de Kivy para iOS

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Mejores Prácticas Implementadas

- ✅ Código limpio y documentado
- ✅ Separación de responsabilidades
- ✅ Patrones de diseño profesionales
- ✅ Componentes reutilizables
- ✅ Gestión centralizada de estilos
- ✅ Animaciones y transiciones suaves
- ✅ Validación de datos
- ✅ Manejo de errores
- ✅ Tests automatizados
- ✅ Type hints en Python

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.

## 👨‍💻 Autor

Desarrollado con 💜 para la comunidad fitness

## 🚀 Próximas Características

- [ ] Gráficas de progreso
- [ ] Recordatorios de entrenamiento
- [ ] Compartir rutinas
- [ ] Modo oscuro/claro
- [ ] Integración con wearables
- [ ] Exportar datos a PDF
- [ ] Comunidad y retos

---

**¡Gracias por usar Xen! 💪🍎**






