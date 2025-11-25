"""
Drawer lateral que se oculta/muestra como Discord
Se oculta al entrar a módulos secundarios
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle
from kivy.animation import Animation
from kivy.properties import NumericProperty

from utils.theme import Theme


class DrawerButton(Button):
    """Botón para el drawer lateral con soporte para iconfonts"""
    
    def __init__(self, icon: str, **kwargs):
        from kivy.uix.label import Label
        from kivy.core.text import LabelBase
        self.theme = Theme()
        
        super().__init__(
            text=icon,
            size_hint_x=1,  # Ocupa todo el ancho disponible del drawer
            size_hint_y=None,
            height=50,  # Altura reducida
            background_color=(0, 0, 0, 0),
            font_size='24sp',  # Tamaño de fuente reducido
            **kwargs
        )
        
        self.color = self.theme.TEXT_WHITE
        self.normal_color = self.theme.TEXT_WHITE
        self.active_color = self.theme.PURPLE
    
    def set_active(self, is_active: bool):
        """Marca el botón como activo o inactivo"""
        self.color = self.active_color if is_active else self.normal_color


class SideDrawer(BoxLayout):
    """
    Drawer lateral que se oculta/muestra con animación
    """
    
    drawer_width = NumericProperty(70)
    
    def __init__(self, on_module_select=None, **kwargs):
        super().__init__(
            orientation='vertical',
            size_hint_x=None,
            width=0,  # Comienza oculto
            padding=[5, 8, 5, 8],  # Padding más pequeño: [izquierda, arriba, derecha, abajo]
            spacing=8,  # Espaciado reducido
            **kwargs
        )
        
        self.theme = Theme()
        self.on_module_select_callback = on_module_select
        self.buttons = {}
        self.current_module = None
        self.is_visible = False  # Comienza oculto
        self.max_width = 70
        self.drawer_width = 0  # Inicializar en 0
        
        self._setup_background()
        self._build_ui()
        
        self.bind(drawer_width=self._update_width)
        
        # Ocultar completamente al inicio
        self.opacity = 0
        for child in self.children[:]:
            child.opacity = 0
    
    def _setup_background(self):
        """Configura el fondo del drawer"""
        with self.canvas.before:
            Color(*self.theme.BG_SIDEBAR)
            self.bg_rect = Rectangle(size=self.size, pos=self.pos)
        
        self.bind(pos=self._update_bg, size=self._update_bg)
    
    def _update_bg(self, *args):
        """Actualiza el fondo"""
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def _update_width(self, instance, value):
        """Actualiza el ancho del drawer"""
        self.width = value
        # Cuando width es 0, ocultar completamente
        if value <= 0:
            self.opacity = 0
        else:
            self.opacity = 1
    
    def _build_ui(self):
        """Construye el contenido del drawer"""
        from kivy.uix.image import Image
        
        # Espacio pequeño arriba
        self.add_widget(Widget(size_hint_y=None, height=3))
        
        # Imagen del logo - más pequeña para que quepa en el drawer
        logo_container = BoxLayout(
            size_hint_y=None,
            height=50,
            orientation='vertical',
            padding=[2, 2, 2, 2]  # Padding interno para contener el logo
        )
        
        logo_img = Image(
            source='assets/images/logoxenlogin.png',
            size_hint=(1, 1),  # Usar size_hint para que se ajuste al contenedor
            fit_mode='contain'  # Ajustar manteniendo proporción
        )
        logo_container.add_widget(logo_img)
        self.add_widget(logo_container)
        
        # Separador
        self.add_widget(Widget(size_hint_y=None, height=10))
        
        # Botones de módulos con texto - tamaño más pequeño
        rutina_btn = DrawerButton('RU')
        rutina_btn.size_hint_y = None
        rutina_btn.height = 50  # Altura reducida
        rutina_btn.font_size = '14sp'  # Tamaño de fuente reducido
        rutina_btn.bind(on_press=lambda x: self._select_module('rutina'))
        self.buttons['rutina'] = rutina_btn
        
        alimentacion_btn = DrawerButton('ALI')
        alimentacion_btn.size_hint_y = None
        alimentacion_btn.height = 50  # Altura reducida
        alimentacion_btn.font_size = '14sp'  # Tamaño de fuente reducido
        alimentacion_btn.bind(on_press=lambda x: self._select_module('alimentacion'))
        self.buttons['alimentacion'] = alimentacion_btn
        
        self.add_widget(rutina_btn)
        self.add_widget(alimentacion_btn)
        
        # Espaciador flexible
        self.add_widget(Widget())
    
    def hide(self):
        """Oculta el drawer con animación"""
        if not self.is_visible:
            return
        
        self.is_visible = False
        anim = Animation(
            drawer_width=0,
            opacity=0,
            duration=0.3,
            transition='out_cubic'
        )
        anim.start(self)
        # Ocultar todos los widgets hijos también
        for child in self.children[:]:
            anim_child = Animation(opacity=0, duration=0.3, transition='out_cubic')
            anim_child.start(child)
    
    def show(self):
        """Muestra el drawer con animación - mantiene posición izquierda"""
        if self.is_visible:
            return
        
        self.is_visible = True
        # NO mover el widget - ya está en la posición correcta (izquierda)
        # Solo animar el ancho y opacidad
        
        # Primero hacer visible
        self.opacity = 1
        # Mostrar todos los widgets hijos también
        for child in self.children[:]:
            child.opacity = 1
        
        anim = Animation(
            drawer_width=self.max_width,
            opacity=1,
            duration=0.25,
            transition='out_cubic'
        )
        anim.start(self)
        
        # Asegurar que todos los widgets hijos sean visibles
        for child in self.children[:]:
            anim_child = Animation(opacity=1, duration=0.25, transition='out_cubic')
            anim_child.start(child)
    
    def _select_module(self, module_name: str):
        """Selecciona un módulo"""
        # Actualizar botones
        for name, btn in self.buttons.items():
            btn.set_active(name == module_name)
        
        self.current_module = module_name
        
        if self.on_module_select_callback:
            self.on_module_select_callback(module_name)

