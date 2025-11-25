"""
Pantalla principal de la aplicación Xen con navegación dual
Menú inferior (Inicio/Perfil) + Drawer lateral (Rutinas/Alimentación)
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle, RoundedRectangle

from screens.base_screen import BaseScreen
from screens.components.bottom_navigation import BottomNavigation
from screens.components.side_drawer import SideDrawer
from screens.modules.inicio_module import InicioModule
from screens.modules.perfil_nuevo_module import PerfilNuevoModule
from screens.modules.rutina_lista_module import RutinaListaModule
from screens.modules.alimentacion_lista_module import AlimentacionListaModule
from utils.theme import Theme, AppConfig


class MainScreen(BaseScreen):
    """
    Pantalla principal con navegación entre módulos
    """
    
    def __init__(self, data_manager, **kwargs):
        """
        Inicializa la pantalla principal
        
        Args:
            data_manager: Gestor de datos de la aplicación
        """
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.current_module = 'bienvenida'
        self.build_ui()
    
    def build_ui(self) -> None:
        """
        Construye interfaz responsiva: drawer izquierdo + contenido que se ajusta dinámicamente
        Bottom nav flotante encima del drawer
        """
        self.theme = Theme()
        
        # FloatLayout principal: permite que bottom_nav flote encima
        main_container = FloatLayout()
        self._set_background(main_container)
        
        # Layout horizontal: drawer IZQUIERDO + contenido (el contenido se ajusta al drawer)
        horizontal_layout = BoxLayout(orientation='horizontal', spacing=0)
        horizontal_layout.size_hint = (1, 1)
        
        # Drawer lateral IZQUIERDO (se expande/contrae) - DEBE agregarse PRIMERO para estar a la izquierda
        self.side_drawer = SideDrawer(
            on_module_select=self.switch_module
        )
        # Vincular cambios de ancho del drawer para ajustar el contenido
        self.side_drawer.bind(width=self._on_drawer_width_change)
        
        # Widget espaciador que solo ocupa una fracción del drawer para reducir el movimiento
        # Solo una parte del drawer empujará el contenido
        self.drawer_spacer = Widget(size_hint_x=None, width=0)
        horizontal_layout.add_widget(self.drawer_spacer)
        
        # Agregar el drawer como overlay después del espaciador
        # Agregar PRIMERO el espaciador - en BoxLayout horizontal, el primer widget va a la IZQUIERDA
        # El drawer se agregará como overlay flotante
        
        # Layout vertical: header + contenido (se ajusta al ancho disponible)
        vertical_layout = BoxLayout(
            orientation='vertical',
            size_hint=(1, 1)  # Ocupa el espacio restante
        )
        # Vincular cambios de tamaño del vertical_layout para actualizar módulos
        vertical_layout.bind(width=self._on_content_width_change)
        
        # Header dinámico
        self.header_container = self._create_header()
        vertical_layout.add_widget(self.header_container)
        
        # Área de contenido principal - SIN padding para que el banner sea completo
        self.content_area = BoxLayout(
            orientation='vertical',
            padding=[0, 0, 0, 0]  # Sin padding para banner completo
        )
        self._set_content_background(self.content_area)
        vertical_layout.add_widget(self.content_area)
        
        # Agregar contenido SEGUNDO - irá a la DERECHA
        horizontal_layout.add_widget(vertical_layout)
        
        # Agregar el layout horizontal al contenedor principal
        main_container.add_widget(horizontal_layout)
        
        # Agregar el drawer como overlay flotante (por encima del contenido)
        self.side_drawer.size_hint = (None, 1)
        self.side_drawer.pos_hint = {'x': 0, 'top': 1}
        main_container.add_widget(self.side_drawer)
        
        # Barra de navegación inferior FLOTANTE (por encima del drawer)
        self.bottom_nav = BottomNavigation(
            on_module_change=self.switch_module
        )
        # Posicionar en la parte inferior, ocupando TODO el ancho (incluso sobre el drawer)
        self.bottom_nav.size_hint = (1, None)
        self.bottom_nav.height = 65  # Altura del bottom nav (de BottomNavigation)
        self.bottom_nav.pos_hint = {'x': 0, 'y': 0}  # Parte inferior izquierda
        main_container.add_widget(self.bottom_nav)
        
        # Ajustar el contenido para que no quede oculto detrás del bottom_nav
        # Agregar padding inferior al vertical_layout para dejar espacio al bottom_nav flotante
        vertical_layout.padding = [0, 0, 0, 65]  # Padding inferior = altura del bottom_nav
        
        self.add_widget(main_container)
        
        # Cargar módulo inicial
        self.switch_module('bienvenida')
    
    def _on_drawer_width_change(self, instance, drawer_width):
        """Se ejecuta cuando cambia el ancho del drawer - ajusta el espaciador para reducir movimiento"""
        from kivy.clock import Clock
        
        # Para módulos de rutina y alimentación, reducir el movimiento
        # Solo una fracción del drawer empujará el contenido (el resto es overlay)
        if self.current_module in ['rutina', 'alimentacion']:
            # Factor de reducción: solo el 50% del drawer empuja el contenido
            # El resto (50%) es overlay y no empuja
            reduction_factor = 0.5
            spacer_width = drawer_width * reduction_factor
            
            # Ajustar el ancho del espaciador (esto es lo que empuja el contenido)
            if hasattr(self, 'drawer_spacer'):
                self.drawer_spacer.width = spacer_width
            
            # Actualizar módulos responsivos después de un pequeño delay
            Clock.schedule_once(lambda dt: self._update_responsive_modules(), 0.1)
        else:
            # Para otros módulos, no usar espaciador (drawer completamente overlay)
            if hasattr(self, 'drawer_spacer'):
                self.drawer_spacer.width = 0
        
        # Recargar imagen del perfil si estamos en ese módulo
        if self.current_module == 'perfil':
            Clock.schedule_once(lambda dt: self._reload_profile_image(), 0.1)
    
    def _update_responsive_modules(self):
        """Actualiza los módulos responsivos después de cambios en el drawer"""
        if hasattr(self, 'content_area') and self.content_area.children:
            current_module = self.content_area.children[0]
            # Actualizar módulos con método de actualización responsiva
            if hasattr(current_module, '_update_responsive_layout'):
                current_module._update_responsive_layout()
            # También disparar cambio de tamaño para módulos que lo usen
            if hasattr(current_module, '_on_size_change'):
                current_module._on_size_change(current_module, (current_module.width, current_module.height))
            # Disparar cambio de ancho
            if hasattr(current_module, '_on_width_change'):
                current_module._on_width_change(current_module, current_module.width)
    
    def _on_content_width_change(self, instance, width):
        """Se ejecuta cuando cambia el ancho del área de contenido - actualiza módulos responsivos"""
        # Cuando el drawer se abre/cierra, el contenido cambia de ancho
        # Necesitamos actualizar los módulos que son responsivos
        if hasattr(self, 'content_area') and self.content_area.children:
            current_module = self.content_area.children[0]
            from kivy.clock import Clock
            
            # Si el módulo tiene método para actualizar layout responsivo, llamarlo
            if hasattr(current_module, '_on_width_change'):
                Clock.schedule_once(lambda dt: current_module._on_width_change(current_module, width), 0.15)
            
            # También actualizar directamente si tiene el método
            if hasattr(current_module, '_update_responsive_layout'):
                Clock.schedule_once(lambda dt: current_module._update_responsive_layout(), 0.15)
            
            # Para el módulo inicio, también disparar el evento de cambio de tamaño
            if hasattr(current_module, '_on_size_change'):
                Clock.schedule_once(lambda dt: current_module._on_size_change(current_module, (width, current_module.height if hasattr(current_module, 'height') else 0)), 0.15)
    
    def _set_background(self, layout) -> None:
        """Configura el fondo para el layout principal"""
        with layout.canvas.before:
            Color(*self.theme.BG_PRIMARY)
            self.rect = Rectangle(size=layout.size, pos=layout.pos)
        layout.bind(size=self._update_rect, pos=self._update_rect)
    
    def _set_content_background(self, layout: BoxLayout) -> None:
        """Configura el fondo del área de contenido"""
        with layout.canvas.before:
            Color(*self.theme.BG_SECONDARY)
            self.content_rect = Rectangle(size=layout.size, pos=layout.pos)
        layout.bind(size=self._update_content_rect, pos=self._update_content_rect)
    
    def _update_rect(self, instance, value) -> None:
        """Actualiza el fondo principal"""
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def _update_content_rect(self, instance, value) -> None:
        """Actualiza el fondo del contenido"""
        self.content_rect.pos = instance.pos
        self.content_rect.size = instance.size
    
    def _create_header(self) -> BoxLayout:
        """Crea el header dinámico - transparente para que el botón esté por encima"""
        header = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            padding=[10, 5, 10, 5]
        )
        
        # Fondo del header - mismo color que el menú inferior
        with header.canvas.before:
            Color(*self.theme.BG_BOTTOM_NAV)  # Magenta oscuro #8B008B (mismo que bottom nav)
            self.header_bg = Rectangle(size=header.size, pos=header.pos)
        
        header.bind(
            pos=lambda i, v: setattr(self.header_bg, 'pos', i.pos),
            size=lambda i, v: setattr(self.header_bg, 'size', i.size)
        )
        
        return header
    
    def _update_header(self, module_name: str):
        """Actualiza el header según el módulo actual"""
        self.header_container.clear_widgets()
        
        # Mapeo de nombres de módulos a títulos
        module_titles = {
            'rutina': 'Mis Rutinas',
            'alimentacion': 'Mis Alimentos',
            'bienvenida': 'Inicio',
            'perfil': 'Perfil'
        }
        
        title_text = module_titles.get(module_name, '')
        
        # NO mostrar el botón del menú lateral en el módulo de perfil
        if module_name != 'perfil':
            # Botón de menú para abrir el menú lateral (esquina superior izquierda)
            menu_btn = Button(
                text='MENU',
                size_hint_x=None,
                width=70,
                background_color=(0, 0, 0, 0),  # Transparente
                color=self.theme.TEXT_PRIMARY,  # Blanco sobre fondo oscuro
                font_size='14sp',
                font_name='GGSans',
                bold=True
            )
            # Agregar borde redondeado con fondo índigo claro
            from kivy.graphics import RoundedRectangle
            with menu_btn.canvas.before:
                Color(*self.theme.BG_CARD)  # Índigo claro para botón
                menu_btn._bg_rect = RoundedRectangle(
                    size=menu_btn.size,
                    pos=menu_btn.pos,
                    radius=[8]
                )
            menu_btn.bind(
                pos=lambda i, v: setattr(menu_btn._bg_rect, 'pos', i.pos),
                size=lambda i, v: setattr(menu_btn._bg_rect, 'size', i.size)
            )
            menu_btn.bind(on_press=self._toggle_drawer)
            
            self.header_container.add_widget(menu_btn)
            
            # Título al lado de la flecha (izquierda, no centrado)
            if title_text:
                title_label = Label(
                    text=title_text,
                    size_hint_x=1,
                    halign='left',
                    valign='middle',
                    font_size='20sp',
                    font_name='GGSans',
                    bold=True,
                    padding=[10, 0, 0, 0]  # Padding izquierdo para separar de la flecha
                )
                title_label.color = self.theme.TEXT_PRIMARY  # Blanco sobre fondo oscuro
                title_label.bind(texture_size=title_label.setter('size'))
                self.header_container.add_widget(title_label)
        else:
            # Para el módulo de perfil, no mostrar título (se quitó según solicitud)
            pass
        
        # El botón "Cerrar Sesión" ahora está dentro del módulo de Perfil
    
    def _toggle_drawer(self, instance):
        """Alterna la visibilidad del drawer lateral"""
        if self.side_drawer.is_visible:
            self.side_drawer.hide()
        else:
            self.side_drawer.show()
        
        # Actualizar módulos responsivos después de la animación del drawer
        from kivy.clock import Clock
        def update_modules(dt):
            if hasattr(self, 'content_area') and self.content_area.children:
                current_module = self.content_area.children[0]
                # Forzar actualización del layout responsivo
                if hasattr(current_module, '_update_responsive_layout'):
                    current_module._update_responsive_layout()
        
        Clock.schedule_once(update_modules, 0.35)
        
        # Recargar imagen del perfil si estamos en ese módulo (después de la animación)
        if self.current_module == 'perfil':
            Clock.schedule_once(lambda dt: self._reload_profile_image(), 0.35)
    
    def _reload_profile_image(self):
        """Recarga la imagen del perfil después de animación del drawer"""
        if hasattr(self.content_area, 'children') and self.content_area.children:
            profile_module = self.content_area.children[0]
            if hasattr(profile_module, 'update_profile_image'):
                profile_module.update_profile_image()
    
    
    def switch_module(self, module: str) -> None:
        """
        Cambia entre los diferentes módulos de la aplicación
        
        Args:
            module: Identificador del módulo a mostrar
        """
        self.current_module = module
        self.content_area.clear_widgets()
        
        # SIEMPRE ocultar el drawer al cambiar de módulo
        self.side_drawer.hide()
        
        # Actualizar header según el módulo
        self._update_header(module)
        
        # Cargar el módulo correspondiente
        module_widget = self._get_module_widget(module)
        if module_widget:
            self.content_area.add_widget(module_widget)
    
    def _get_module_widget(self, module: str):
        """
        Obtiene el widget correspondiente al módulo solicitado
        
        Args:
            module: Identificador del módulo
            
        Returns:
            Widget: Instancia del módulo correspondiente
        """
        modules = {
            'bienvenida': InicioModule,
            'perfil': PerfilNuevoModule,
            'rutina': RutinaListaModule,
            'alimentacion': AlimentacionListaModule
        }
        
        module_class = modules.get(module)
        if module_class:
            return module_class(self.data_manager)
        return None
    
    def logout(self, instance=None) -> None:
        """
        Cierra la sesión del usuario y regresa al login
        
        Args:
            instance: Instancia del botón (opcional)
        """
        self.data_manager.logout_user()
        self.manager.current = 'login'