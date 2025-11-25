"""
Sidebar expandible con iconos personalizados para navegación
Implementa patrón Component con animaciones suaves
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle, Rectangle
from kivy.animation import Animation
from kivy.properties import BooleanProperty, NumericProperty

from utils.theme import Theme, AppConfig
from utils.icons import IconManager


class SidebarButton(Button):
    """
    Botón personalizado para el sidebar con icono y texto
    """
    
    def __init__(self, module_name: str, is_active: bool = False, **kwargs):
        """
        Inicializa el botón del sidebar
        
        Args:
            module_name: Nombre del módulo
            is_active: Si el botón está activo
        """
        self.theme = Theme()
        self.module_name = module_name
        self.is_active = is_active
        
        # Obtener icono y texto
        self.icon = IconManager.get_module_icon(module_name)
        self.text_label = IconManager.get_module_text(module_name)
        
        super().__init__(
            text=f'{self.icon} {self.text_label}',
            size_hint_y=None,
            height=55,
            background_color=(0, 0, 0, 0),
            font_size=AppConfig.FONT_SIZE_NORMAL,
            halign='left',
            valign='middle',
            **kwargs
        )
        
        self.bind(size=self.update_text_size)
        self._setup_background()
        self.update_style(is_active)
    
    def update_text_size(self, *args):
        """Actualiza el tamaño del texto"""
        self.text_size = (self.width - 20, None)
    
    def _setup_background(self):
        """Configura el fondo del botón"""
        with self.canvas.before:
            self.bg_color = Color(0, 0, 0, 0)
            self.bg_rect = RoundedRectangle(
                size=self.size,
                pos=self.pos,
                radius=[AppConfig.BORDER_RADIUS_SMALL]
            )
        
        self.bind(pos=self._update_bg, size=self._update_bg)
    
    def _update_bg(self, *args):
        """Actualiza el fondo cuando cambia tamaño o posición"""
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def update_style(self, is_active: bool):
        """
        Actualiza el estilo según el estado
        
        Args:
            is_active: Si el botón está activo
        """
        self.is_active = is_active
        
        if is_active:
            # Estilo activo - fondo morado
            self.bg_color.rgba = self.theme.PURPLE
            self.color = self.theme.TEXT_WHITE
        else:
            # Estilo inactivo - transparente
            self.bg_color.rgba = (0, 0, 0, 0)
            self.color = self.theme.TEXT_SECONDARY
    
    def on_press(self):
        """Animación al presionar"""
        if not self.is_active:
            anim = Animation(
                duration=AppConfig.ANIMATION_DURATION_FAST
            )
            # Cambiar a un gris suave al presionar
            self.bg_color.rgba = (*self.theme.TEXT_SECONDARY[:3], 0.1)
            anim.start(self)
    
    def set_collapsed(self, collapsed: bool):
        """
        Ajusta el texto según el estado colapsado
        
        Args:
            collapsed: Si el sidebar está colapsado
        """
        if collapsed:
            self.text = self.icon
        else:
            self.text = f'{self.icon} {self.text_label}'


class ExpandableSidebar(BoxLayout):
    """
    Sidebar expandible con animaciones y iconos personalizados
    """
    
    is_expanded = BooleanProperty(True)
    current_width = NumericProperty(AppConfig.SIDEBAR_WIDTH_EXPANDED)
    
    def __init__(self, on_module_change=None, on_logout=None, **kwargs):
        """
        Inicializa el sidebar expandible
        
        Args:
            on_module_change: Callback para cambio de módulo
            on_logout: Callback para logout
        """
        super().__init__(
            orientation='vertical',
            size_hint_x=None,
            width=AppConfig.SIDEBAR_WIDTH_EXPANDED,
            padding=10,
            spacing=8,
            **kwargs
        )
        
        self.theme = Theme()
        self.on_module_change_callback = on_module_change
        self.on_logout_callback = on_logout
        self.current_module = 'bienvenida'
        self.module_buttons = {}
        
        self._setup_background()
        self._build_ui()
        
        self.bind(current_width=self._update_width)
    
    def _setup_background(self):
        """Configura el fondo del sidebar"""
        with self.canvas.before:
            Color(*self.theme.BG_SIDEBAR)
            self.bg_rect = Rectangle(size=self.size, pos=self.pos)
        
        self.bind(pos=self._update_bg, size=self._update_bg)
    
    def _update_bg(self, *args):
        """Actualiza el fondo"""
        self.bg_rect.pos = self.pos
        self.bg_rect.size = self.size
    
    def _build_ui(self):
        """Construye la interfaz del sidebar"""
        # Botón de menú para colapsar/expandir
        self.menu_btn = self._create_menu_button()
        self.add_widget(self.menu_btn)
        
        # Logo/Título
        self.title_label = self._create_title()
        self.add_widget(self.title_label)
        
        # Espaciador
        self.add_widget(Widget(size_hint_y=None, height=20))
        
        # Botones de módulos
        modules = ['bienvenida', 'rutina', 'alimentacion', 'perfil']
        for module in modules:
            btn = SidebarButton(
                module_name=module,
                is_active=(module == self.current_module)
            )
            btn.bind(on_press=lambda x, m=module: self.switch_module(m))
            self.module_buttons[module] = btn
            self.add_widget(btn)
        
        # Espaciador flexible
        self.add_widget(Widget())
        
        # Botón de logout
        self.logout_btn = self._create_logout_button()
        self.add_widget(self.logout_btn)
    
    def _create_menu_button(self) -> Button:
        """Crea el botón de menú"""
        btn = Button(
            text=IconManager.MENU,
            size_hint_y=None,
            height=50,
            background_color=(0, 0, 0, 0),
            color=self.theme.TEXT_WHITE,
            font_size='24sp',
            bold=True
        )
        btn.bind(on_press=self.toggle_sidebar)
        return btn
    
    def _create_title(self) -> Label:
        """Crea el título del sidebar"""
        return Label(
            text='XEN',
            font_size=AppConfig.FONT_SIZE_LARGE,
            size_hint_y=None,
            height=40,
            color=self.theme.PURPLE,
            bold=True
        )
    
    def _create_logout_button(self) -> SidebarButton:
        """Crea el botón de logout"""
        btn = SidebarButton(module_name='logout')
        btn.bg_color.rgba = (*self.theme.ERROR[:3], 0.2)
        btn.color = self.theme.ERROR
        btn.bind(on_press=self._handle_logout)
        return btn
    
    def toggle_sidebar(self, *args):
        """Alterna entre expandido y colapsado"""
        self.is_expanded = not self.is_expanded
        
        # Animar el ancho
        target_width = (AppConfig.SIDEBAR_WIDTH_EXPANDED 
                       if self.is_expanded 
                       else AppConfig.SIDEBAR_WIDTH_COLLAPSED)
        
        anim = Animation(
            current_width=target_width,
            duration=AppConfig.SIDEBAR_ANIMATION_DURATION,
            transition='out_cubic'
        )
        anim.start(self)
        
        # Actualizar botones
        for btn in self.module_buttons.values():
            btn.set_collapsed(not self.is_expanded)
        self.logout_btn.set_collapsed(not self.is_expanded)
        
        # Mostrar/ocultar título
        if self.is_expanded:
            self.title_label.text = 'XEN'
        else:
            self.title_label.text = ''
    
    def _update_width(self, instance, value):
        """Actualiza el ancho del sidebar"""
        self.width = value
    
    def switch_module(self, module_name: str):
        """
        Cambia el módulo activo
        
        Args:
            module_name: Nombre del módulo a activar
        """
        if module_name == self.current_module:
            return
        
        # Desactivar botón anterior
        if self.current_module in self.module_buttons:
            self.module_buttons[self.current_module].update_style(False)
        
        # Activar nuevo botón
        self.current_module = module_name
        if module_name in self.module_buttons:
            self.module_buttons[module_name].update_style(True)
        
        # Llamar callback
        if self.on_module_change_callback:
            self.on_module_change_callback(module_name)
    
    def _handle_logout(self, *args):
        """Maneja el evento de logout"""
        if self.on_logout_callback:
            self.on_logout_callback()


