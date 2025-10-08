"""
Pantalla de inicio de sesión para la aplicación Xen
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.image import AsyncImage
from kivy.graphics import Color, Rectangle

from screens.base_screen import BaseScreen


class LoginScreen(BaseScreen):
    """
    Pantalla de autenticación de usuarios
    """
    
    def __init__(self, data_manager, **kwargs):
        """
        Inicializa la pantalla de login
        
        Args:
            data_manager: Gestor de datos de la aplicación
        """
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.build_ui()
    
    def build_ui(self) -> None:
        """
        Construye la interfaz de usuario de la pantalla de login
        """
        # Layout principal
        main_layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        self._set_background(main_layout)
        
        # Logo
        logo = self._create_logo()
        main_layout.add_widget(logo)
        
        # Título
        title = self._create_title()
        main_layout.add_widget(title)
        
        # Formulario de login
        form_layout = self._create_login_form()
        main_layout.add_widget(form_layout)
        
        self.add_widget(main_layout)
    
    def _set_background(self, layout: BoxLayout) -> None:
        """
        Configura el fondo oscuro para el layout
        
        Args:
            layout (BoxLayout): Layout al que aplicar el fondo
        """
        with layout.canvas.before:
            Color(0.15, 0.15, 0.15, 1)
            self.rect = Rectangle(size=layout.size, pos=layout.pos)
        layout.bind(size=self._update_rect, pos=self._update_rect)
    
    def _update_rect(self, instance, value) -> None:
        """
        Actualiza el tamaño y posición del fondo
        
        Args:
            instance: Instancia del widget
            value: Valor del cambio
        """
        self.rect.pos = instance.pos
        self.rect.size = instance.size
    
    def _create_logo(self) -> AsyncImage:
        """
        Crea el widget del logo
        
        Returns:
            AsyncImage: Widget del logo
        """
        return AsyncImage(
            source='https://images.pexels.com/photos/841130/pexels-photo-841130.jpeg?auto=compress&cs=tinysrgb&w=120&h=120&fit=crop',
            size_hint_y=None,
            height='120dp'
        )
    
    def _create_title(self) -> Label:
        """
        Crea el título de la aplicación
        
        Returns:
            Label: Widget del título
        """
        return Label(
            text='Xen',
            font_size='36sp',
            size_hint_y=None,
            height='80dp',
            color=(1, 1, 1, 1)
        )
    
    def _create_login_form(self) -> GridLayout:
        """
        Crea el formulario de inicio de sesión
        
        Returns:
            GridLayout: Layout del formulario
        """
        form_layout = GridLayout(cols=1, spacing=15, size_hint_y=None)
        form_layout.bind(minimum_height=form_layout.setter('height'))
        
        # Campos de entrada
        self.username_input = self._create_text_input('Usuario')
        self.password_input = self._create_text_input('Contraseña', password=True)
        
        # Botones
        login_btn = self._create_button('Iniciar Sesión', (0.3, 0.6, 0.9, 1), self.login)
        register_btn = self._create_button('Registrarse', (0.4, 0.7, 0.4, 1), self.go_to_register)
        
        # Agregar widgets al formulario
        form_layout.add_widget(self.username_input)
        form_layout.add_widget(self.password_input)
        form_layout.add_widget(login_btn)
        form_layout.add_widget(register_btn)
        
        return form_layout
    
    def _create_text_input(self, hint_text: str, password: bool = False) -> TextInput:
        """
        Crea un campo de texto estilizado
        
        Args:
            hint_text (str): Texto de sugerencia
            password (bool): Si es campo de contraseña
            
        Returns:
            TextInput: Campo de texto configurado
        """
        return TextInput(
            hint_text=hint_text,
            password=password,
            multiline=False,
            size_hint_y=None,
            height='48dp',
            background_color=(0.25, 0.25, 0.25, 1),
            foreground_color=(1, 1, 1, 1)
        )
    
    def _create_button(self, text: str, color: tuple, callback) -> Button:
        """
        Crea un botón estilizado
        
        Args:
            text (str): Texto del botón
            color (tuple): Color RGBa del botón
            callback: Función a ejecutar al presionar
            
        Returns:
            Button: Botón configurado
        """
        btn = Button(
            text=text,
            size_hint_y=None,
            height='48dp',
            background_color=color
        )
        btn.bind(on_press=callback)
        return btn
    
    def login(self, instance) -> None:
        """
        Maneja el proceso de inicio de sesión
        
        Args:
            instance: Instancia del botón
        """
        username = self.username_input.text.strip()
        password = self.password_input.text
        
        # Validar campos
        if not self.validate_required_fields([username, password], ['Usuario', 'Contraseña']):
            return
        
        # Intentar login
        success, message = self.data_manager.login_user(username, password)
        
        if success:
            self.manager.current = 'main'
        else:
            self.show_popup("Error", message)
    
    def go_to_register(self, instance) -> None:
        """
        Navega a la pantalla de registro
        
        Args:
            instance: Instancia del botón
        """
        self.manager.current = 'register'