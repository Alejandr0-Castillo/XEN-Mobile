"""
Pantalla principal de la aplicación Xen con navegación lateral
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import AsyncImage
from kivy.graphics import Color, Rectangle

from screens.base_screen import BaseScreen
from screens.modules.bienvenida_module import BienvenidaModule
from screens.modules.rutina_module import RutinaModule
from screens.modules.alimentacion_module import AlimentacionModule
from screens.modules.perfil_module import PerfilModule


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
        Construye la interfaz de usuario de la pantalla principal
        """
        # Layout principal horizontal
        main_layout = BoxLayout(orientation='horizontal')
        self._set_background(main_layout)
        
        # Barra lateral
        sidebar = self._create_sidebar()
        main_layout.add_widget(sidebar)
        
        # Área de contenido principal
        self.content_area = BoxLayout(orientation='vertical', padding=20)
        main_layout.add_widget(self.content_area)
        
        self.add_widget(main_layout)
        
        # Cargar módulo inicial
        self.switch_module('bienvenida')
    
    def _set_background(self, layout: BoxLayout) -> None:
        """
        Configura el fondo oscuro para el layout principal
        
        Args:
            layout (BoxLayout): Layout al que aplicar el fondo
        """
        with layout.canvas.before:
            Color(0.15, 0.15, 0.15, 1)
            self.rect = Rectangle(size=layout.size, pos=layout.pos)
        layout.bind(size=self._update_rect, pos=self._update_rect)
    
    def _update_rect(self, instance, value) -> None:
        """
        Actualiza el tamaño y posición del fondo principal
        
        Args:
            instance: Instancia del widget
            value: Valor del cambio
        """
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def _create_sidebar(self) -> BoxLayout:
        """
        Crea la barra lateral de navegación
        
        Returns:
            BoxLayout: Barra lateral configurada
        """
        sidebar = BoxLayout(
            orientation='vertical',
            size_hint_x=None,
            width='200dp',
            padding=10,
            spacing=10
        )
        
        # Fondo de la barra lateral
        self._set_sidebar_background(sidebar)
        
        # Logo
        logo = self._create_sidebar_logo()
        sidebar.add_widget(logo)
        
        # Título
        title = self._create_sidebar_title()
        sidebar.add_widget(title)
        
        # Espaciador
        sidebar.add_widget(Label(text='', size_hint_y=None, height='20dp'))
        
        # Botones de módulos
        self._create_module_buttons(sidebar)
        
        # Espaciador para empujar logout al fondo
        sidebar.add_widget(Label(text=''))
        
        # Botón de logout
        logout_btn = self._create_logout_button()
        sidebar.add_widget(logout_btn)
        
        return sidebar
    
    def _set_sidebar_background(self, sidebar: BoxLayout) -> None:
        """
        Configura el fondo de la barra lateral
        
        Args:
            sidebar (BoxLayout): Barra lateral
        """
        with sidebar.canvas.before:
            Color(0.1, 0.1, 0.1, 1)
            self.sidebar_rect = Rectangle(size=sidebar.size, pos=sidebar.pos)
        sidebar.bind(size=self._update_sidebar_rect, pos=self._update_sidebar_rect)
    
    def _update_sidebar_rect(self, instance, value) -> None:
        """
        Actualiza el tamaño y posición del fondo de la barra lateral
        
        Args:
            instance: Instancia del widget
            value: Valor del cambio
        """
        self.sidebar_rect.pos = instance.pos
        self.sidebar_rect.size = instance.size
    
    def _create_sidebar_logo(self) -> AsyncImage:
        """
        Crea el logo pequeño para la barra lateral
        
        Returns:
            AsyncImage: Widget del logo
        """
        return AsyncImage(
            source='https://images.pexels.com/photos/841130/pexels-photo-841130.jpeg?auto=compress&cs=tinysrgb&w=60&h=60&fit=crop',
            size_hint_y=None,
            height='60dp'
        )
    
    def _create_sidebar_title(self) -> Label:
        """
        Crea el título en la barra lateral
        
        Returns:
            Label: Widget del título
        """
        return Label(
            text='Xen',
            font_size='24sp',
            size_hint_y=None,
            height='40dp',
            color=(1, 1, 1, 1)
        )
    
    def _create_module_buttons(self, sidebar: BoxLayout) -> None:
        """
        Crea los botones de navegación entre módulos
        
        Args:
            sidebar (BoxLayout): Barra lateral donde agregar los botones
        """
        # Botones de módulos
        self.bienvenida_btn = self._create_module_button(
            '🏠 Inicio', 'bienvenida', (0.3, 0.6, 0.9, 1)
        )
        self.rutina_btn = self._create_module_button(
            '💪 Rutina', 'rutina', (0.2, 0.2, 0.2, 1)
        )
        self.alimentacion_btn = self._create_module_button(
            '🍎 Alimentación', 'alimentacion', (0.2, 0.2, 0.2, 1)
        )
        self.perfil_btn = self._create_module_button(
            '👤 Perfil', 'perfil', (0.2, 0.2, 0.2, 1)
        )
        
        sidebar.add_widget(self.bienvenida_btn)
        sidebar.add_widget(self.rutina_btn)
        sidebar.add_widget(self.alimentacion_btn)
        sidebar.add_widget(self.perfil_btn)
    
    def _create_module_button(self, text: str, module: str, color: tuple) -> Button:
        """
        Crea un botón de módulo
        
        Args:
            text (str): Texto del botón
            module (str): Identificador del módulo
            color (tuple): Color del botón
            
        Returns:
            Button: Botón configurado
        """
        btn = Button(
            text=text,
            size_hint_y=None,
            height='50dp',
            background_color=color
        )
        btn.bind(on_press=lambda x: self.switch_module(module))
        return btn
    
    def _create_logout_button(self) -> Button:
        """
        Crea el botón de cerrar sesión
        
        Returns:
            Button: Botón de logout configurado
        """
        logout_btn = Button(
            text='🚪 Salir',
            size_hint_y=None,
            height='50dp',
            background_color=(0.7, 0.3, 0.3, 1)
        )
        logout_btn.bind(on_press=self.logout)
        return logout_btn
    
    def switch_module(self, module: str) -> None:
        """
        Cambia entre los diferentes módulos de la aplicación
        
        Args:
            module (str): Identificador del módulo a mostrar
        """
        self.current_module = module
        self.content_area.clear_widgets()
        
        # Actualizar colores de botones activos
        self._update_button_colors(module)
        
        # Cargar módulo correspondiente
        module_widget = self._get_module_widget(module)
        if module_widget:
            self.content_area.add_widget(module_widget)
    
    def _update_button_colors(self, active_module: str) -> None:
        """
        Actualiza los colores de los botones según el módulo activo
        
        Args:
            active_module (str): Módulo actualmente activo
        """
        active_color = (0.3, 0.6, 0.9, 1)
        inactive_color = (0.2, 0.2, 0.2, 1)
        
        self.bienvenida_btn.background_color = active_color if active_module == 'bienvenida' else inactive_color
        self.rutina_btn.background_color = active_color if active_module == 'rutina' else inactive_color
        self.alimentacion_btn.background_color = active_color if active_module == 'alimentacion' else inactive_color
        self.perfil_btn.background_color = active_color if active_module == 'perfil' else inactive_color
    
    def _get_module_widget(self, module: str):
        """
        Obtiene el widget correspondiente al módulo solicitado
        
        Args:
            module (str): Identificador del módulo
            
        Returns:
            Widget: Instancia del módulo correspondiente
        """
        modules = {
            'bienvenida': BienvenidaModule,
            'rutina': RutinaModule,
            'alimentacion': AlimentacionModule,
            'perfil': PerfilModule
        }
        
        module_class = modules.get(module)
        if module_class:
            return module_class(self.data_manager)
        return None
    
    def logout(self, instance) -> None:
        """
        Cierra la sesión del usuario y regresa al login
        
        Args:
            instance: Instancia del botón
        """
        self.data_manager.logout_user()
        self.manager.current = 'login'