"""
Widgets personalizados y reutilizables para la aplicación Xen
Implementa Factory Pattern para creación consistente de componentes UI
"""

from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.graphics import Color, RoundedRectangle, Line
from kivy.animation import Animation
from kivy.properties import ListProperty

from utils.theme import Theme, AppConfig


class ModernTextInput(TextInput):
    """
    Campo de texto moderno con estilo personalizado
    """
    
    def __init__(self, hint_text: str = '', password: bool = False, input_filter=None, **kwargs):
        """
        Inicializa el input moderno
        
        Args:
            hint_text: Texto de placeholder
            password: Si es campo de contraseña
            input_filter: Filtro de entrada (None, 'int', 'float')
        """
        theme = Theme()
        
        # Extraer size_hint_y, height y multiline de kwargs para evitar duplicados
        size_hint_y = kwargs.pop('size_hint_y', None)
        height = kwargs.pop('height', AppConfig.BUTTON_HEIGHT)
        multiline = kwargs.pop('multiline', False)  # Por defecto False, pero puede ser True desde kwargs
        
        # Configuración base del TextInput
        super().__init__(
            hint_text=hint_text,
            password=password,
            multiline=multiline,  # Usar el valor de kwargs o False por defecto
            size_hint_y=size_hint_y,
            height=height,
            background_color=(1, 1, 1, 1),  # Fondo blanco
            foreground_color=theme.INPUT_TEXT,
            cursor_color=theme.PURPLE,
            hint_text_color=theme.INPUT_HINT,
            padding=[15, 12, 15, 12],
            font_size=AppConfig.FONT_SIZE_SMALL,
            font_name='GGSans',
            input_filter=input_filter,
            **kwargs
        )
        
        self.theme = theme
        self.normal_bg = theme.INPUT_BG
        self.focused_bg = theme.PURPLE_LIGHT
        
        # Aplicar estilo inicial
        self._apply_style()
        self.bind(focus=self._on_focus_change)
    
    def _apply_style(self):
        """Aplica el estilo visual al input"""
        # Usar el sistema de background de Kivy directamente
        self.background_normal = ''
        self.background_active = ''
        self.background_color = self.normal_bg
    
    def _on_focus_change(self, instance, focused):
        """Cambia el color cuando el input recibe/pierde foco"""
        if focused:
            # Color más claro cuando tiene foco
            self.background_color = (0.95, 0.95, 0.98, 1)
        else:
            # Color normal
            self.background_color = self.normal_bg


class ModernButton(Button):
    """
    Botón moderno con efectos y animaciones
    """
    
    bg_color = ListProperty([0, 0, 0, 1])
    
    def __init__(self, text: str = '', button_type: str = 'primary', **kwargs):
        """
        Inicializa el botón moderno
        
        Args:
            text: Texto del botón
            button_type: Tipo de botón ('primary', 'secondary', 'success', 'danger', 'outline')
        """
        theme = Theme()
        self.theme = theme
        self.button_type = button_type
        
        # Extraer size_hint_y y height de kwargs para evitar duplicados
        size_hint_y = kwargs.pop('size_hint_y', None)
        height = kwargs.pop('height', AppConfig.BUTTON_HEIGHT)
        
        # Configurar color según tipo
        if button_type == 'primary':
            self.bg_color = list(theme.PURPLE)
            text_color = theme.TEXT_WHITE
        elif button_type == 'secondary':
            self.bg_color = list(theme.PINK_DARK)
            text_color = theme.TEXT_WHITE
        elif button_type == 'success':
            self.bg_color = list(theme.SUCCESS)
            text_color = theme.TEXT_WHITE
        elif button_type == 'danger':
            self.bg_color = list(theme.ERROR)
            text_color = theme.TEXT_WHITE
        elif button_type == 'outline':
            self.bg_color = [0, 0, 0, 0]
            text_color = theme.PURPLE
        else:
            self.bg_color = list(theme.PURPLE)
            text_color = theme.TEXT_WHITE
        
        # Preparar argumentos base
        base_kwargs = {
            'text': text,
            'background_color': (0, 0, 0, 0),  # Transparente para usar custom
            'color': text_color,
            'font_size': AppConfig.FONT_SIZE_SMALL,
            'font_name': 'GGSans',
            'bold': True,
        }
        
        # Combinar con kwargs restantes PRIMERO (que ya no tienen size_hint_y ni height)
        base_kwargs.update(kwargs)
        
        # Luego establecer size_hint_y y height (sobrescribiendo cualquier valor residual)
        base_kwargs['size_hint_y'] = size_hint_y
        base_kwargs['height'] = height
        
        super().__init__(**base_kwargs)
        
        self._setup_background()
        self.bind(on_press=self._on_press_animation)
        self.bind(on_release=self._on_release_animation)
    
    def _setup_background(self):
        """Configura el fondo redondeado del botón"""
        with self.canvas.before:
            Color(*self.bg_color)
            self.bg_rect = RoundedRectangle(
                size=self.size,
                pos=self.pos,
                radius=[AppConfig.BORDER_RADIUS_MEDIUM]
            )
        
        self.bind(pos=self._update_bg, size=self._update_bg)
        self.bind(bg_color=self._update_color)
    
    def _update_bg(self, *args):
        """Actualiza el fondo cuando cambia tamaño o posición"""
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def _update_color(self, *args):
        """Actualiza el color del fondo"""
        self.canvas.before.clear()
        with self.canvas.before:
            Color(*self.bg_color)
            self.bg_rect = RoundedRectangle(
                size=self.size,
                pos=self.pos,
                radius=[AppConfig.BORDER_RADIUS_MEDIUM]
            )
    
    def _on_press_animation(self, *args):
        """Animación al presionar el botón"""
        # Oscurecer el color
        if self.button_type != 'outline':
            darker = Theme.darken_color(tuple(self.bg_color[:3]) + (1,), 0.85)
            anim = Animation(bg_color=darker, duration=0.1)
            anim.start(self)
    
    def _on_release_animation(self, *args):
        """Animación al soltar el botón"""
        # Volver al color original
        if self.button_type == 'primary':
            original_color = self.theme.PURPLE
        elif self.button_type == 'secondary':
            original_color = self.theme.PINK_DARK
        elif self.button_type == 'success':
            original_color = self.theme.SUCCESS
        elif self.button_type == 'danger':
            original_color = self.theme.ERROR
        else:
            original_color = self.theme.PURPLE
        
        anim = Animation(bg_color=original_color, duration=0.1)
        anim.start(self)


class ModernLabel(Label):
    """
    Label moderno con estilo consistente
    """
    
    def __init__(self, text: str = '', label_type: str = 'normal', **kwargs):
        """
        Inicializa el label moderno
        
        Args:
            text: Texto del label
            label_type: Tipo de label ('title', 'subtitle', 'normal', 'small', 'caption')
        """
        theme = Theme()
        
        # Configurar según tipo
        if label_type == 'title':
            font_size = AppConfig.FONT_SIZE_XLARGE
            color = theme.TEXT_PRIMARY
            bold = True
        elif label_type == 'subtitle':
            font_size = AppConfig.FONT_SIZE_LARGE
            color = theme.TEXT_PRIMARY
            bold = True
        elif label_type == 'normal':
            font_size = AppConfig.FONT_SIZE_NORMAL
            color = theme.TEXT_PRIMARY
            bold = False
        elif label_type == 'small':
            font_size = AppConfig.FONT_SIZE_SMALL
            color = theme.TEXT_SECONDARY
            bold = False
        elif label_type == 'caption':
            font_size = AppConfig.FONT_SIZE_XSMALL
            color = theme.TEXT_SECONDARY
            bold = False
        else:
            font_size = AppConfig.FONT_SIZE_NORMAL
            color = theme.TEXT_PRIMARY
            bold = False
        
        super().__init__(
            text=text,
            font_size=font_size,
            font_name='GGSans',
            color=color,
            bold=bold,
            **kwargs
        )


class Card(Label):
    """
    Tarjeta con sombra y bordes redondeados
    """
    
    def __init__(self, **kwargs):
        theme = Theme()
        super().__init__(**kwargs)
        
        with self.canvas.before:
            Color(*theme.BG_CARD)
            self.bg_rect = RoundedRectangle(
                size=self.size,
                pos=self.pos,
                radius=[AppConfig.BORDER_RADIUS_MEDIUM]
            )
        
        self.bind(pos=self._update_rect, size=self._update_rect)
    
    def _update_rect(self, *args):
        """Actualiza el rectángulo de fondo"""
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size


