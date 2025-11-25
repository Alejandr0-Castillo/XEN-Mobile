"""
Pantalla de inicio de sesión para la aplicación Xen
Diseño minimalista estilo imagen de referencia con fondo blanco
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.widget import Widget
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle, RoundedRectangle, Ellipse
from kivy.animation import Animation
from kivy.core.window import Window

from screens.base_screen import BaseScreen
from utils.theme import Theme, AppConfig
from utils.widgets import ModernLabel


class LoginScreen(BaseScreen):
    """
    Pantalla de autenticación de usuarios con diseño minimalista
    """
    
    def __init__(self, data_manager, **kwargs):
        """
        Inicializa la pantalla de login
        
        Args:
            data_manager: Gestor de datos de la aplicación
        """
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.theme = Theme()
        self.build_ui()
    
    def build_ui(self) -> None:
        """
        Construye la interfaz de usuario estilo imagen de referencia
        """
        # Layout principal con fondo índigo oscuro #4B0082
        main_layout = FloatLayout()
        self._set_background(main_layout)
        
        # Contenedor central con fondo ligeramente más claro para contraste
        center_container = FloatLayout(
            size_hint=(None, None),
            size=(Window.width * 0.9, Window.height * 0.85),
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )
        
        # Fondo índigo claro para el contenedor (contraste)
        with center_container.canvas.before:
            Color(*self.theme.BG_CARD)  # Índigo claro para cards
            self.card_bg = RoundedRectangle(
                size=center_container.size,
                pos=center_container.pos,
                radius=[20]
            )
        
        center_container.bind(
            size=lambda i, v: setattr(self.card_bg, 'size', i.size) if hasattr(self, 'card_bg') else None,
            pos=lambda i, v: setattr(self.card_bg, 'pos', i.pos) if hasattr(self, 'card_bg') else None
        )
        
        # Contenedor interno con padding
        inner_container = BoxLayout(
            orientation='vertical',
            spacing=20,
            padding=[40, 40, 40, 40],
            size_hint=(1, 1)
        )
        
        # Espaciador arriba
        inner_container.add_widget(Widget(size_hint_y=None, height=20))
        
        # Formulario (el logo irá dentro del formulario arriba)
        form_container = self._create_login_form()
        inner_container.add_widget(form_container)
        
        center_container.add_widget(inner_container)
        main_layout.add_widget(center_container)
        self.add_widget(main_layout)
        
        # Animación de entrada
        self._animate_entrance(center_container)
    
    def _set_background(self, layout: FloatLayout) -> None:
        """
        Configura el fondo índigo oscuro #4B0082
        
        Args:
            layout: Layout al que aplicar el fondo
        """
        with layout.canvas.before:
            # Fondo índigo oscuro #4B0082
            Color(*self.theme.BG_PRIMARY)
            self.rect = Rectangle(size=layout.size, pos=layout.pos)
        
        layout.bind(size=self._update_background, pos=self._update_background)
    
    def _update_background(self, instance, value) -> None:
        """Actualiza el fondo cuando cambia el tamaño"""
        if hasattr(self, 'rect'):
            self.rect.pos = instance.pos
            self.rect.size = instance.size
    
    def _create_login_form(self) -> BoxLayout:
        """
        Crea el formulario de login con iconos y botón circular
        
        Returns:
            BoxLayout: Layout del formulario
        """
        form_container = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=15
        )
        form_container.bind(minimum_height=form_container.setter('height'))
        
        # Logo arriba del formulario
        logo_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=100,
            padding=[0, 0, 0, 10]
        )
        logo_container.add_widget(Widget(size_hint_x=1))  # Espaciador izquierdo
        
        logo_img = Image(
            source='assets/images/logoxenlogin.png',
            size_hint=(None, None),
            size=(100, 100),
            fit_mode='contain',
            opacity=1.0
        )
        logo_container.add_widget(logo_img)
        logo_container.add_widget(Widget(size_hint_x=1))  # Espaciador derecho
        form_container.add_widget(logo_container)
        
        # Importar IconManager y iconfonts helper
        from utils.icons import IconManager
        from utils.iconfonts_helper import get_icon_text
        
        # Campo Username (sin icono) - más pequeño
        username_field = self._create_input_field('Usuario', '', False)
        self.username_input = username_field['input']
        form_container.add_widget(username_field['container'])
        
        # Campo Password (sin botón integrado)
        password_field = self._create_input_field('Contraseña', '', True)
        self.password_input = password_field['input']
        form_container.add_widget(password_field['container'])
        
        # Forgot password link
        forgot_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=30
        )
        forgot_container.add_widget(Widget(size_hint_x=1))
        
        forgot_label = Label(
            text='Forgot password?',
            size_hint_x=None,
            width=150,
            halign='right',
            color=self.theme.TEXT_SECONDARY,  # Gris claro sobre fondo oscuro
            font_size='12sp'
        )
        forgot_container.add_widget(forgot_label)
        form_container.add_widget(forgot_container)
        
        # Espaciador más grande antes del botón Ingresar
        form_container.add_widget(Widget(size_hint_y=None, height=40))
        
        # Botón Ingresar (separado y más abajo)
        login_btn_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=55
        )
        login_btn_container.add_widget(Widget(size_hint_x=1))  # Espaciador izquierdo
        
        # Botón cyan neón con texto "Ingresar"
        login_btn = Button(
            text='Ingresar',
            size_hint=(None, None),
            size=(120, 55),
            background_color=(0, 0, 0, 0),  # Transparente para usar canvas
            color=self.theme.WHITE,  # Texto blanco
            font_size='16sp',
            font_name='GGSans',
            bold=True
        )
        login_btn.bind(on_press=self.login)
        
        # Fondo redondeado cyan neón (más oscuro)
        from kivy.graphics import RoundedRectangle
        btn_bg_ref = [None]
        with login_btn.canvas.before:
            Color(*self.theme.NEON_CYAN)  # Cyan neón (más oscuro ahora)
            btn_bg_ref[0] = RoundedRectangle(
                size=login_btn.size,
                pos=login_btn.pos,
                radius=[12]
            )
        
        def update_btn_bg(instance, value):
            if btn_bg_ref[0]:
                btn_bg_ref[0].pos = instance.pos
                btn_bg_ref[0].size = instance.size
        
        login_btn.bind(pos=update_btn_bg, size=update_btn_bg)
        
        login_btn_container.add_widget(login_btn)
        login_btn_container.add_widget(Widget(size_hint_x=1))  # Espaciador derecho
        form_container.add_widget(login_btn_container)
        
        # Espaciador
        form_container.add_widget(Widget(size_hint_y=None, height=30))
        
        # Botón Register en la parte inferior izquierda
        register_btn = self._create_register_button()
        form_container.add_widget(register_btn)
        
        return form_container
    
    def _create_input_field(self, hint_text: str, icon_text: str, is_password: bool = False) -> dict:
        """
        Crea un campo de entrada con icono a la izquierda
        
        Args:
            hint_text: Texto de placeholder
            icon_text: Icono (emoji)
            is_password: Si es campo de contraseña
            
        Returns:
            dict: Diccionario con 'container' y 'input'
        """
        from kivy.uix.textinput import TextInput
        
        # Contenedor horizontal - más pequeño
        field_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=45,  # Reducido de 55 a 45
            spacing=12,
            padding=[12, 0, 12, 0]
        )
        
        # Fondo índigo claro para inputs sobre fondo oscuro
        field_bg_ref = [None]
        field_border_ref = [None]
        
        with field_container.canvas.before:
            Color(*self.theme.INPUT_BG)  # Índigo claro para inputs
            field_bg_ref[0] = RoundedRectangle(
                size=field_container.size,
                pos=field_container.pos,
                radius=[12]
            )
        
        # Contorno celeste para el campo de input
        with field_container.canvas.after:
            Color(*self.theme.SKY_BLUE)  # Celeste para el contorno
            from kivy.graphics import Line
            field_border_ref[0] = Line(
                rounded_rectangle=(
                    field_container.x, field_container.y,
                    field_container.width, field_container.height,
                    12  # Radio igual al RoundedRectangle
                ),
                width=2  # Grosor del borde
            )
        
        def update_bg(instance, value):
            if field_bg_ref[0]:
                field_bg_ref[0].pos = instance.pos
                field_bg_ref[0].size = instance.size
            if field_border_ref[0]:
                field_border_ref[0].rounded_rectangle = (
                    instance.x, instance.y,
                    instance.width, instance.height,
                    12
                )
        
        field_container.bind(pos=update_bg, size=update_bg)
        
        # Input (sin icono) - texto blanco sobre fondo oscuro
        if is_password:
            input_field = TextInput(
                hint_text=hint_text,
                password=True,
                size_hint_y=None,
                height=45,  # Reducido de 55 a 45
                background_color=(0, 0, 0, 0),
                foreground_color=self.theme.INPUT_TEXT,  # Texto blanco
                hint_text_color=self.theme.INPUT_HINT,  # Hint text gris claro
                cursor_color=self.theme.NEON_CYAN,  # Cursor cyan neón
                padding=[12, 12, 12, 12],  # Padding reducido
                font_size=AppConfig.FONT_SIZE_NORMAL,
                multiline=False
            )
        else:
            input_field = TextInput(
                hint_text=hint_text,
                size_hint_y=None,
                height=45,  # Reducido de 55 a 45
                background_color=(0, 0, 0, 0),
                foreground_color=self.theme.INPUT_TEXT,  # Texto blanco
                hint_text_color=self.theme.INPUT_HINT,  # Hint text gris claro
                cursor_color=self.theme.NEON_CYAN,  # Cursor cyan neón
                padding=[12, 12, 12, 12],  # Padding reducido
                font_size=AppConfig.FONT_SIZE_NORMAL,
                multiline=False
            )
        
        field_container.add_widget(input_field)
        
        return {'container': field_container, 'input': input_field}
    
    def _create_password_field_with_button(self, hint_text: str, icon_text: str) -> dict:
        """
        Crea el campo de password con botón circular a la derecha
        
        Args:
            hint_text: Texto de placeholder
            icon_text: Icono
            
        Returns:
            dict: Diccionario con 'container' y 'input'
        """
        from kivy.uix.textinput import TextInput
        from kivy.graphics import RoundedRectangle
        
        # Contenedor horizontal para campo + botón - más pequeño
        row_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=45,  # Reducido de 55 a 45
            spacing=10
        )
        
        # Campo de entrada - más pequeño
        field_container = BoxLayout(
            orientation='horizontal',
            size_hint_x=1,
            size_hint_y=None,
            height=45,  # Reducido de 55 a 45
            spacing=12,
            padding=[12, 0, 0, 0]
        )
        
        # Fondo índigo claro para inputs
        field_bg_ref = [None]
        field_border_ref = [None]
        with field_container.canvas.before:
            Color(*self.theme.INPUT_BG)  # Índigo claro para inputs
            field_bg_ref[0] = RoundedRectangle(
                size=field_container.size,
                pos=field_container.pos,
                radius=[12]
            )
        
        # Contorno celeste para el campo de input
        with field_container.canvas.after:
            Color(*self.theme.SKY_BLUE)  # Celeste para el contorno
            from kivy.graphics import Line
            field_border_ref[0] = Line(
                rounded_rectangle=(
                    field_container.x, field_container.y,
                    field_container.width, field_container.height,
                    12  # Radio igual al RoundedRectangle
                ),
                width=2  # Grosor del borde
            )
        
        def update_bg(instance, value):
            if field_bg_ref[0]:
                field_bg_ref[0].pos = instance.pos
                field_bg_ref[0].size = instance.size
            if field_border_ref[0]:
                field_border_ref[0].rounded_rectangle = (
                    instance.x, instance.y,
                    instance.width, instance.height,
                    12
                )
        
        field_container.bind(pos=update_bg, size=update_bg)
        
        # Input (sin icono) - texto blanco sobre fondo oscuro
        input_field = TextInput(
            hint_text=hint_text,
            password=True,
            size_hint_y=None,
            height=45,  # Reducido de 55 a 45
            background_color=(0, 0, 0, 0),
            foreground_color=self.theme.INPUT_TEXT,  # Texto blanco
            hint_text_color=self.theme.INPUT_HINT,  # Hint text gris claro
            cursor_color=self.theme.NEON_CYAN,  # Cursor cyan neón
            padding=[12, 12, 12, 12],  # Padding reducido
            font_size=AppConfig.FONT_SIZE_NORMAL,
            multiline=False
        )
        
        field_container.add_widget(input_field)
        
        # Botón cyan neón con texto "Ingresar"
        login_btn = Button(
            text='Ingresar',
            size_hint=(None, None),
            size=(120, 55),
            background_color=(0, 0, 0, 0),  # Transparente para usar canvas
            color=self.theme.WHITE,  # Texto blanco
            font_size='16sp',
            font_name='GGSans',
            bold=True
        )
        login_btn.bind(on_press=self.login)
        
        # Fondo redondeado cyan neón
        from kivy.graphics import RoundedRectangle
        btn_bg_ref = [None]
        with login_btn.canvas.before:
            Color(*self.theme.NEON_CYAN)  # Cyan neón
            btn_bg_ref[0] = RoundedRectangle(
                size=login_btn.size,
                pos=login_btn.pos,
                radius=[12]
            )
        
        def update_btn_bg(instance, value):
            if btn_bg_ref[0]:
                btn_bg_ref[0].pos = instance.pos
                btn_bg_ref[0].size = instance.size
        
        login_btn.bind(pos=update_btn_bg, size=update_btn_bg)
        
        row_container.add_widget(field_container)
        row_container.add_widget(login_btn)
        
        return {'container': row_container, 'input': input_field}
    
    def _create_register_button(self) -> BoxLayout:
        """
        Crea el botón Register en la parte inferior izquierda
        
        Returns:
            BoxLayout: Contenedor con el botón
        """
        btn_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=45
        )
        
        # Botón Registrarse pequeño, rojo, redondeado
        register_btn = Button(
            text='Registrarse',
            size_hint=(None, None),
            size=(120, 45),
            background_color=(0, 0, 0, 0),
            color=(1, 1, 1, 1),
            font_size='14sp',
            bold=True
        )
        register_btn.bind(on_press=self.go_to_register)
        
        # Fondo magenta oscuro redondeado (mismo que bottom nav)
        btn_bg_ref = [None]
        with register_btn.canvas.before:
            Color(*self.theme.BG_BOTTOM_NAV)  # Magenta oscuro #8B008B
            btn_bg_ref[0] = RoundedRectangle(
                size=register_btn.size,
                pos=register_btn.pos,
                radius=[8]
            )
        
        def update_btn_bg(instance, value):
            if btn_bg_ref[0]:
                btn_bg_ref[0].pos = instance.pos
                btn_bg_ref[0].size = instance.size
        
        register_btn.bind(pos=update_btn_bg, size=update_btn_bg)
        
        btn_container.add_widget(register_btn)
        btn_container.add_widget(Widget(size_hint_x=1))
        
        return btn_container
    
    def _animate_entrance(self, container) -> None:
        """
        Anima la entrada del formulario
        
        Args:
            container: Contenedor a animar
        """
        container.opacity = 0
        
        anim = Animation(
            opacity=1,
            duration=AppConfig.ANIMATION_DURATION_SLOW,
            transition='out_cubic'
        )
        anim.start(container)
    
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
