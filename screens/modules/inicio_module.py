"""
Módulo de Inicio con diseño similar a imagen de referencia
Sección horizontal para tips de ejercicio y vertical para alimentación
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle
from kivy.clock import Clock

from utils.theme import Theme, AppConfig
from utils.widgets import ModernLabel
from utils.tips_manager import TipsManager


class InicioModule(BoxLayout):
    """Módulo de inicio con tips en formato horizontal (ejercicio) y vertical (alimentación)"""
    
    def __init__(self, data_manager, **kwargs):
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.theme = Theme()
        self.orientation = 'vertical'
        self.padding = [AppConfig.PADDING_MEDIUM, AppConfig.PADDING_MEDIUM, AppConfig.PADDING_MEDIUM, AppConfig.PADDING_MEDIUM + 65]
        self.spacing = 20
        
        # Gestor de tips
        self.tips_manager = TipsManager(rotation_seconds=10)
        
        self.build_ui()
        
        # Programar actualización de tips
        Clock.schedule_interval(self.update_tips, 1)
        
        # Vincular cambios de ancho para responsividad
        self.bind(size=self._on_size_change, width=self._on_width_change)
    
    def _on_size_change(self, instance, size):
        """Ajusta el layout cuando cambia el tamaño (por drawer)"""
        self._update_responsive_layout()
    
    def _on_width_change(self, instance, width):
        """Ajusta el layout cuando cambia el ancho (por drawer)"""
        from kivy.clock import Clock
        # Programar actualización después de un pequeño delay para que la animación termine
        Clock.schedule_once(lambda dt: self._update_responsive_layout(), 0.1)
    
    def _update_responsive_layout(self):
        """Actualiza el layout para ser responsivo al drawer"""
        available_width = self.width - (self.padding[0] + self.padding[2]) if self.width > 0 else 300
        
        # Actualizar título
        if hasattr(self, 'title_label'):
            self.title_label.text_size = (available_width, None)
        
        # Actualizar tarjetas horizontales de ejercicio
        if hasattr(self, 'ejercicio_horizontal_layout'):
            for child in self.ejercicio_horizontal_layout.children:
                if isinstance(child, BoxLayout):
                    for widget in child.children:
                        if isinstance(widget, ModernLabel):
                            # Las tarjetas horizontales tienen ancho fijo, solo ajustar texto interno
                            widget.texture_update()
        
        # Actualizar tarjetas verticales de alimentación
        if hasattr(self, 'alimentacion_container'):
            for child in self.alimentacion_container.children:
                if isinstance(child, BoxLayout):
                    for widget in child.children:
                        if isinstance(widget, ModernLabel):
                            widget.text_size = (available_width - 24, None)
                            widget.texture_update()
    
    def build_ui(self) -> None:
        """Construye la interfaz del módulo"""
        # Título principal (como "Clubs" en la imagen)
        title_container = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            spacing=10
        )
        
        self.title_label = ModernLabel(
            text='Tips',
            label_type='title',
            size_hint_x=1,
            halign='left',
            valign='middle'
        )
        self.title_label.color = self.theme.TEXT_PRIMARY
        title_container.add_widget(self.title_label)
        self.add_widget(title_container)
        
        # Separador pequeño
        self.add_widget(Widget(size_hint_y=None, height=10))
        
        # Sección de Tips de Ejercicio (horizontal scroll - como "Clubs")
        ejercicio_section = self._create_ejercicio_section()
        self.add_widget(ejercicio_section)
        
        # Separador entre secciones
        self.add_widget(Widget(size_hint_y=None, height=25))
        
        # Sección de Tips de Alimentación (vertical list - como "Train")
        alimentacion_section = self._create_alimentacion_section()
        self.add_widget(alimentacion_section)
    
    def _create_ejercicio_section(self) -> BoxLayout:
        """Crea la sección horizontal de tips de ejercicio"""
        section_container = BoxLayout(orientation='vertical', size_hint_y=None, spacing=10)
        
        # Título de sección
        section_title = ModernLabel(
            text='Ejercicio',
            label_type='subtitle',
            size_hint_y=None,
            height=35,
            halign='left'
        )
        section_title.color = self.theme.TEXT_PRIMARY
        section_container.add_widget(section_title)
        
        # Scroll horizontal para tips de ejercicio
        scroll_horizontal = ScrollView(
            do_scroll_x=True,
            do_scroll_y=False,
            bar_width=0,  # Ocultar scrollbar horizontal
            scroll_type=['bars', 'content']
        )
        
        self.ejercicio_horizontal_layout = BoxLayout(
            orientation='horizontal',
            size_hint_x=None,
            spacing=12,
            padding=[0, 0, 12, 0]
        )
        self.ejercicio_horizontal_layout.bind(minimum_width=self.ejercicio_horizontal_layout.setter('width'))
        
        scroll_horizontal.add_widget(self.ejercicio_horizontal_layout)
        
        # Contenedor para el scroll con altura fija
        scroll_container = BoxLayout(orientation='vertical', size_hint_y=None, height=140)
        scroll_container.add_widget(scroll_horizontal)
        section_container.add_widget(scroll_container)
        
        return section_container
    
    def _create_alimentacion_section(self) -> BoxLayout:
        """Crea la sección vertical de tips de alimentación"""
        section_container = BoxLayout(orientation='vertical', size_hint_y=1, spacing=10)
        
        # Título de sección con "All" a la derecha (como en la imagen)
        title_row = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=35,
            spacing=10
        )
        
        section_title = ModernLabel(
            text='Alimentación',
            label_type='subtitle',
            size_hint_x=1,
            halign='left'
        )
        section_title.color = self.theme.TEXT_PRIMARY
        
        # Opcional: "All" text (como en la imagen pero no clickeable por ahora)
        all_label = ModernLabel(
            text='',
            label_type='small',
            size_hint_x=None,
            width=0
        )
        all_label.color = self.theme.SUCCESS
        
        title_row.add_widget(section_title)
        title_row.add_widget(all_label)
        section_container.add_widget(title_row)
        
        # Scroll vertical para tips de alimentación
        scroll_vertical = ScrollView(
            bar_width=4,
            scroll_type=['bars', 'content'],
            bar_inactive_color=[0.5, 0.5, 0.5, 0.3]
        )
        
        self.alimentacion_container = GridLayout(
            cols=1,
            spacing=12,
            size_hint_y=None
        )
        self.alimentacion_container.bind(minimum_height=self.alimentacion_container.setter('height'))
        
        scroll_vertical.add_widget(self.alimentacion_container)
        section_container.add_widget(scroll_vertical)
        
        return section_container
    
    def _create_ejercicio_card(self, text: str) -> BoxLayout:
        """Crea una tarjeta horizontal para tip de ejercicio"""
        card = BoxLayout(
            orientation='vertical',
            size_hint_x=None,
            width=200,  # Ancho fijo para tarjetas horizontales
            size_hint_y=None,
            height=120,
            padding=[15, 10, 15, 10],
            spacing=5
        )
        
        # Fondo de la tarjeta
        with card.canvas.before:
            Color(*self.theme.BG_CARD)
            card_bg = RoundedRectangle(
                size=card.size,
                pos=card.pos,
                radius=[AppConfig.BORDER_RADIUS_MEDIUM]
            )
        
        def update_bg(*args):
            card_bg.pos = card.pos
            card_bg.size = card.size
        
        card.bind(pos=update_bg, size=update_bg)
        
        # Texto del tip
        label = ModernLabel(
            text=text,
            label_type='normal',
            halign='left',
            valign='top'
        )
        label.text_size = (170, None)  # Ancho fijo dentro de la tarjeta
        label.color = self.theme.TEXT_PRIMARY
        label.texture_update()
        
        card.add_widget(label)
        return card
    
    def _create_alimentacion_card(self, text: str) -> BoxLayout:
        """Crea una tarjeta vertical para tip de alimentación (como items de lista)"""
        card = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=70,
            padding=[12, 8, 12, 8],
            spacing=12
        )
        
        # Fondo de la tarjeta
        with card.canvas.before:
            Color(*self.theme.BG_CARD)
            card_bg = RoundedRectangle(
                size=card.size,
                pos=card.pos,
                radius=[AppConfig.BORDER_RADIUS_MEDIUM]
            )
        
        def update_bg(*args):
            card_bg.pos = card.pos
            card_bg.size = card.size
        
        card.bind(pos=update_bg, size=update_bg)
        
        # Ícono pequeño (placeholder - solo espacio)
        icon_space = Widget(size_hint_x=None, width=30)
        card.add_widget(icon_space)
        
        # Contenedor de texto
        text_container = BoxLayout(orientation='vertical', size_hint_x=1, spacing=4)
        
        # Texto principal
        label = ModernLabel(
            text=text,
            label_type='normal',
            halign='left',
            valign='middle'
        )
        available_width = self.width - (self.padding[0] + self.padding[2]) - 60 if self.width > 0 else 250
        label.text_size = (available_width, None)
        label.color = self.theme.TEXT_PRIMARY
        label.texture_update()
        
        text_container.add_widget(label)
        card.add_widget(text_container)
        
        return card
    
    def update_tips(self, dt=None) -> None:
        """Actualiza los tips si es necesario"""
        tips_alim, tips_ejer = self.tips_manager.get_current_tips()
        
        # Limpiar contenedores
        if hasattr(self, 'alimentacion_container'):
            self.alimentacion_container.clear_widgets()
        if hasattr(self, 'ejercicio_horizontal_layout'):
            self.ejercicio_horizontal_layout.clear_widgets()
        
        # Agregar tips de ejercicio (horizontal - máximo 3)
        for tip in tips_ejer[:3]:
            card = self._create_ejercicio_card(tip)
            self.ejercicio_horizontal_layout.add_widget(card)
        
        # Agregar tips de alimentación (vertical - máximo 3)
        for tip in tips_alim[:3]:
            card = self._create_alimentacion_card(tip)
            self.alimentacion_container.add_widget(card)
