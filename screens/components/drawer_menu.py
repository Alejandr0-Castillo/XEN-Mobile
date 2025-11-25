"""
Menú lateral (drawer) con logo y accesos a módulos
Estilo moderno inspirado en Discord
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle
from kivy.animation import Animation

from utils.theme import Theme, AppConfig
from utils.icons import IconManager


class DrawerButton(Button):
    """Botón para el drawer menu"""
    
    def __init__(self, module_name: str, **kwargs):
        self.theme = Theme()
        self.module_name = module_name
        
        # Obtener icono y texto
        icon = IconManager.get_module_icon(module_name)
        text_label = IconManager.get_module_text(module_name)
        
        super().__init__(
            text=f'{icon}\n{text_label}',
            size_hint_y=None,
            height=70,
            background_color=(0, 0, 0, 0),
            font_size='14sp',
            halign='center',
            **kwargs
        )
        
        self.color = self.theme.TEXT_WHITE


class DrawerMenu(BoxLayout):
    """
    Menú lateral desplegable con logo y módulos
    """
    
    def __init__(self, on_module_select=None, **kwargs):
        super().__init__(
            orientation='vertical',
            size_hint_x=None,
            width=0,  # Empezar oculto
            padding=10,
            spacing=15,
            **kwargs
        )
        
        self.theme = Theme()
        self.on_module_select_callback = on_module_select
        self.is_open = False
        
        self._setup_background()
        self._build_ui()
    
    def _setup_background(self):
        """Configura el fondo oscuro del drawer"""
        with self.canvas.before:
            Color(*self.theme.BG_SIDEBAR)
            self.bg_rect = Rectangle(size=self.size, pos=self.pos)
        
        self.bind(pos=self._update_bg, size=self._update_bg)
    
    def _update_bg(self, *args):
        """Actualiza el fondo"""
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def _build_ui(self):
        """Construye el contenido del drawer"""
        # Logo/imagen superior (placeholder)
        logo_container = BoxLayout(size_hint_y=None, height=80)
        with logo_container.canvas:
            Color(*self.theme.PURPLE, 0.3)
            self.logo_bg = Rectangle(
                size=(60, 60),
                pos=(logo_container.x + 20, logo_container.y + 10)
            )
        self.add_widget(logo_container)
        
        # Espaciador
        self.add_widget(Widget(size_hint_y=None, height=20))
        
        # Botones de módulos
        rutina_btn = DrawerButton('rutina')
        rutina_btn.bind(on_press=lambda x: self._select_module('rutina'))
        
        alimentacion_btn = DrawerButton('alimentacion')
        alimentacion_btn.bind(on_press=lambda x: self._select_module('alimentacion'))
        
        self.add_widget(rutina_btn)
        self.add_widget(alimentacion_btn)
        
        # Espaciador flexible
        self.add_widget(Widget())
    
    def toggle(self):
        """Abre/cierra el drawer con animación"""
        target_width = 200 if not self.is_open else 0
        anim = Animation(
            width=target_width,
            duration=0.3,
            transition='out_cubic'
        )
        anim.start(self)
        self.is_open = not self.is_open
    
    def close(self):
        """Cierra el drawer"""
        if self.is_open:
            self.toggle()
    
    def _select_module(self, module_name: str):
        """Maneja la selección de un módulo"""
        self.close()
        if self.on_module_select_callback:
            self.on_module_select_callback(module_name)

