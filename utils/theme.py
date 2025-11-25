"""
Sistema de colores y temas centralizado para la aplicación Xen
Implementa patrón Singleton para gestión consistente de colores
"""

from typing import Tuple


class Theme:
    """
    Clase Singleton para gestionar el tema de colores de la aplicación
    
    Paleta de colores:
    - Principal: Blanco crema
    - Secundario: Morado
    - Terciario: Rosado oscuro
    """
    
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Theme, cls).__new__(cls)
            cls._instance._initialize_colors()
        return cls._instance
    
    def _initialize_colors(self) -> None:
        """Inicializa la paleta de colores de la aplicación"""
        
        # Colores principales según especificación del diseñador
        # Fondo principal: índigo oscuro #4B0082 (en lugar de blanco)
        self.BG_MAIN = self._hex_to_rgba('#4B0082')  # Índigo oscuro principal
        # Panel inferior: magenta oscuro #8B008B
        self.BG_BOTTOM_NAV = self._hex_to_rgba('#8B008B')  # Magenta oscuro para bottom nav
        # Panel lateral: color de la imagen #1A0033
        self.BG_SIDEBAR = self._hex_to_rgba('#1A0033')  # Índigo muy oscuro para sidebar
        # Azul neón cyan para acentos (más oscuro)
        self.NEON_CYAN = self._hex_to_rgba('#00CCCC')  # Cyan neón más oscuro (antes #00FFFF)
        # Blanco para textos sobre fondos oscuros
        self.WHITE = (1, 1, 1, 1)
        
        # Color celeste para contornos de inputs
        self.SKY_BLUE = self._hex_to_rgba('#87CEEB')  # Celeste para bordes
        
        # Colores principales (compatibilidad)
        self.CREAM_WHITE = self.WHITE  # Blanco para textos
        self.PURPLE = self.NEON_CYAN  # Cyan neón para acentos principales
        self.PURPLE_LIGHT = self._hex_to_rgba('#33CCCC')  # Cyan más claro (ajustado)
        self.PURPLE_DARK = self._hex_to_rgba('#008888')  # Cyan más oscuro
        self.PINK_DARK = self.NEON_CYAN  # Usar cyan para elementos destacados
        self.PINK = self.NEON_CYAN  # Usar cyan
        
        # Colores para login y registro (usar fondo principal)
        self.TEAL_DARK = self.BG_MAIN  # Fondo principal
        self.TEAL_LIGHT = self.NEON_CYAN  # Cyan neón (más oscuro)
        self.TEAL_MEDIUM = self._hex_to_rgba('#008888')  # Cyan medio (más oscuro)
        
        # Colores de fondo
        self.BG_PRIMARY = self.BG_MAIN  # Índigo oscuro #4B0082 (reemplaza blanco)
        self.BG_SECONDARY = self._hex_to_rgba('#3A0066')  # Índigo más oscuro para variación
        self.BG_CARD = self._hex_to_rgba('#5A0088')  # Índigo claro para cards (contraste con fondo)
        self.DARK_BG = self.BG_SIDEBAR  # Para compatibilidad
        
        # Colores de texto (blanco sobre fondos oscuros)
        self.TEXT_PRIMARY = self.WHITE  # Blanco para textos principales sobre fondos oscuros
        self.TEXT_SECONDARY = self._hex_to_rgba('#CCCCCC')  # Gris claro para textos secundarios
        self.TEXT_WHITE = self.WHITE  # Blanco
        self.TEXT_ON_PURPLE = self.WHITE  # Blanco sobre fondos oscuros
        self.TEXT_ON_DARK = self.WHITE  # Blanco sobre fondo oscuro
        self.TEXT_NEON = self.NEON_CYAN  # Cyan neón para texto destacado
        
        # Colores funcionales (más oscuros)
        self.SUCCESS = self._hex_to_rgba('#00CC66')  # Verde neón más oscuro (antes #00FF88)
        self.ERROR = self._hex_to_rgba('#CC0055')  # Rojo más oscuro (antes #FF3366)
        self.WARNING = self._hex_to_rgba('#FF8800')  # Amarillo/naranja (ligeramente más oscuro)
        self.INFO = self.NEON_CYAN  # Cyan neón para información
        
        # Colores de inputs (contraste con fondo oscuro)
        self.INPUT_BG = self._hex_to_rgba('#5A0088')  # Índigo claro para inputs
        self.INPUT_BORDER = self.SKY_BLUE  # Borde celeste para contornos
        self.INPUT_TEXT = self.WHITE  # Texto blanco en inputs
        self.INPUT_HINT = self._hex_to_rgba('#AAAAAA')  # Hint text gris claro
    
    @staticmethod
    def _hex_to_rgba(hex_color: str) -> Tuple[float, float, float, float]:
        """
        Convierte color hexadecimal a RGBA para Kivy
        
        Args:
            hex_color (str): Color en formato hexadecimal (#RRGGBB)
            
        Returns:
            Tuple[float, float, float, float]: Color en formato RGBA (0-1)
        """
        hex_color = hex_color.lstrip('#')
        r = int(hex_color[0:2], 16) / 255.0
        g = int(hex_color[2:4], 16) / 255.0
        b = int(hex_color[4:6], 16) / 255.0
        return (r, g, b, 1)
    
    @staticmethod
    def darken_color(color: Tuple[float, float, float, float], factor: float = 0.8) -> Tuple[float, float, float, float]:
        """
        Oscurece un color por un factor dado
        
        Args:
            color: Color RGBA original
            factor: Factor de oscurecimiento (0-1)
            
        Returns:
            Color oscurecido
        """
        return (color[0] * factor, color[1] * factor, color[2] * factor, color[3])
    
    @staticmethod
    def lighten_color(color: Tuple[float, float, float, float], factor: float = 1.2) -> Tuple[float, float, float, float]:
        """
        Aclara un color por un factor dado
        
        Args:
            color: Color RGBA original
            factor: Factor de aclarado (>1)
            
        Returns:
            Color aclarado
        """
        return (
            min(color[0] * factor, 1),
            min(color[1] * factor, 1),
            min(color[2] * factor, 1),
            color[3]
        )


class AppConfig:
    """
    Configuración global de la aplicación
    Implementa constantes y configuraciones generales
    """
    
    # Configuración de ventana para móvil
    WINDOW_WIDTH = 360  # Ancho popular para móviles
    WINDOW_HEIGHT = 640  # Alto estándar
    
    # Configuración de sidebar
    SIDEBAR_WIDTH_EXPANDED = 200
    SIDEBAR_WIDTH_COLLAPSED = 60
    SIDEBAR_ANIMATION_DURATION = 0.3
    
    # Configuración de animaciones
    ANIMATION_DURATION_FAST = 0.2
    ANIMATION_DURATION_NORMAL = 0.3
    ANIMATION_DURATION_SLOW = 0.5
    
    # Fuentes (reducidas para móvil)
    FONT_SIZE_XLARGE = '24sp'
    FONT_SIZE_LARGE = '20sp'
    FONT_SIZE_MEDIUM = '16sp'
    FONT_SIZE_NORMAL = '14sp'
    FONT_SIZE_SMALL = '12sp'
    FONT_SIZE_XSMALL = '10sp'
    
    # Espaciado
    PADDING_XLARGE = 40
    PADDING_LARGE = 30
    PADDING_MEDIUM = 20
    PADDING_SMALL = 10
    PADDING_XSMALL = 5
    
    # Altura de elementos
    BUTTON_HEIGHT = 48
    INPUT_HEIGHT = 48
    TITLE_HEIGHT = 60
    
    # Bordes redondeados
    BORDER_RADIUS_LARGE = 20
    BORDER_RADIUS_MEDIUM = 12
    BORDER_RADIUS_SMALL = 8


