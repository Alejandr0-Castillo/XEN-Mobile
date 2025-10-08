"""
Pantalla de registro de nuevos usuarios para la aplicación Xen
"""

from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.graphics import Color, Rectangle

from screens.base_screen import BaseScreen


class RegisterScreen(BaseScreen):
    """
    Pantalla de registro de nuevos usuarios
    """
    
    def __init__(self, data_manager, **kwargs):
        """
        Inicializa la pantalla de registro
        
        Args:
            data_manager: Gestor de datos de la aplicación
        """
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.build_ui()
    
    def build_ui(self) -> None:
        """
        Construye la interfaz de usuario de la pantalla de registro
        """
        # Layout principal
        main_layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        self._set_background(main_layout)
        
        # Título
        title = self._create_title()
        main_layout.add_widget(title)
        
        # Formulario de registro
        form_layout = self._create_register_form()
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
    
    def _create_title(self) -> Label:
        """
        Crea el título de la pantalla de registro
        
        Returns:
            Label: Widget del título
        """
        return Label(
            text='Registro en Xen',
            font_size='28sp',
            size_hint_y=None,
            height='80dp',
            color=(1, 1, 1, 1)
        )
    
    def _create_register_form(self) -> GridLayout:
        """
        Crea el formulario de registro
        
        Returns:
            GridLayout: Layout del formulario
        """
        form_layout = GridLayout(cols=1, spacing=15, size_hint_y=None)
        form_layout.bind(minimum_height=form_layout.setter('height'))
        
        # Campos de entrada
        self.username_input = self._create_text_input('Usuario')
        self.email_input = self._create_text_input('Email')
        self.password_input = self._create_text_input('Contraseña', password=True)
        self.confirm_password_input = self._create_text_input('Confirmar Contraseña', password=True)
        
        # Botones
        register_btn = self._create_button('Registrarse', (0.4, 0.7, 0.4, 1), self.register)
        back_btn = self._create_button('Volver', (0.7, 0.4, 0.4, 1), self.go_back)
        
        # Agregar widgets al formulario
        form_layout.add_widget(self.username_input)
        form_layout.add_widget(self.email_input)
        form_layout.add_widget(self.password_input)
        form_layout.add_widget(self.confirm_password_input)
        form_layout.add_widget(register_btn)
        form_layout.add_widget(back_btn)
        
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
    
    def register(self, instance) -> None:
        """
        Maneja el proceso de registro de nuevo usuario
    
        Args:
        instance: Instancia del botón
        """
        username = self.username_input.text.strip()
        email = self.email_input.text.strip()
        password = self.password_input.text
        confirm_password = self.confirm_password_input.text
    
    # Validar campos requeridos - FORMA CORREGIDA
        if not self.validate_required_fields(
            [self.username_input, self.email_input, self.password_input, self.confirm_password_input], 
            ['Usuario', 'Email', 'Contraseña', 'Confirmar Contraseña']
        ):
            return
    
    # Validar coincidencia de contraseñas
        if password != confirm_password:
            self.show_popup("Error", "Las contraseñas no coinciden")
            return
    
    # Validar formato de email básico
        if '@' not in email or '.' not in email:
            self.show_popup("Error", "Por favor ingresa un email válido")
            return
    
    # Intentar registro
        success, message = self.data_manager.register_user(username, password, email)
    
        if success:
            self.show_popup("Éxito", message)
            # Regresar al login después de 2 segundos
            Clock.schedule_once(lambda dt: setattr(self.manager, 'current', 'login'), 2)
        else:
            self.show_popup("Error", message)

    def go_back(self, instance) -> None:
        """
        Regresa a la pantalla de login
        
        Args:
            instance: Instancia del botón
        """
        self.manager.current = 'login'