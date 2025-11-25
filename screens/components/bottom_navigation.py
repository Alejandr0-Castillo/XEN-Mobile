"""
Barra de navegación inferior para móvil
Diseño moderno tipo app móvil con iconos
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle

from utils.theme import Theme, AppConfig
from utils.icons import IconManager
from utils.iconfonts_helper import get_icon_text


class NavButton(Button):
    """Botón de navegación para la barra inferior"""
    
    def __init__(self, module_name: str, is_active: bool = False, **kwargs):
        self.theme = Theme()
        self.module_name = module_name
        self.is_active = is_active
        
        # Solo texto, sin iconos
        self.text_label = IconManager.get_module_text(module_name)
        
        super().__init__(
            text=self.text_label,
            size_hint_x=0.5,
            background_color=(0, 0, 0, 0),
            font_size='14sp',
            font_name='GGSans',
            halign='center',
            **kwargs
        )
        
        self.update_style(is_active)
    
    def update_style(self, is_active: bool):
        """Actualiza el estilo según el estado"""
        self.is_active = is_active
        
        if is_active:
            self.color = self.theme.NEON_CYAN  # Cyan neón para activo
        else:
            self.color = self.theme.TEXT_SECONDARY  # Gris claro para inactivo


class BottomNavigation(BoxLayout):
    """
    Barra de navegación inferior tipo app móvil
    """
    
    def __init__(self, on_module_change=None, **kwargs):
        super().__init__(
            orientation='horizontal',
            size_hint_y=None,
            height=65,
            **kwargs
        )
        
        self.theme = Theme()
        self.on_module_change_callback = on_module_change
        self.current_module = 'bienvenida'
        self.nav_buttons = {}
        
        self._setup_background()
        self._build_ui()
    
    def _setup_background(self):
        """Configura el fondo de la barra de navegación"""
        with self.canvas.before:
            Color(*self.theme.BG_BOTTOM_NAV)  # Magenta oscuro #8B008B
            self.bg_rect = Rectangle(size=self.size, pos=self.pos)
        
        self.bind(pos=self._update_bg, size=self._update_bg)
    
    def _update_bg(self, *args):
        """Actualiza el fondo"""
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def _build_ui(self):
        """Construye los botones de navegación - Solo Inicio y Perfil"""
        # Solo 2 módulos principales
        modules = ['bienvenida', 'perfil']
        
        for module in modules:
            btn = NavButton(
                module_name=module,
                is_active=(module == self.current_module)
            )
            btn.bind(on_press=lambda x, m=module: self.switch_module(m))
            self.nav_buttons[module] = btn
            self.add_widget(btn)
        
        # Ajustar tamaño de botones (solo 2)
        for btn in self.nav_buttons.values():
            btn.size_hint_x = 0.5
    
    def switch_module(self, module_name: str):
        """Cambia el módulo activo"""
        if module_name == self.current_module:
            return
        
        # Desactivar botón anterior
        if self.current_module in self.nav_buttons:
            self.nav_buttons[self.current_module].update_style(False)
        
        # Activar nuevo botón
        self.current_module = module_name
        if module_name in self.nav_buttons:
            self.nav_buttons[module_name].update_style(True)
        
        # Llamar callback
        if self.on_module_change_callback:
            self.on_module_change_callback(module_name)