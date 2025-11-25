"""
Módulo de bienvenida con tips de alimentación y ejercicio
Diseño moderno con colores personalizados
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.widget import Widget
from kivy.graphics import Color, RoundedRectangle

from utils.theme import Theme, AppConfig
from utils.widgets import ModernLabel


class BienvenidaModule(BoxLayout):
    """
    Módulo de bienvenida con información útil para el usuario
    """
    
    def __init__(self, data_manager, **kwargs):
        """
        Inicializa el módulo de bienvenida
        
        Args:
            data_manager: Gestor de datos de la aplicación
        """
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.theme = Theme()
        self.orientation = 'vertical'
        self.padding = AppConfig.PADDING_LARGE
        self.spacing = 20
        self.build_ui()
    
    def build_ui(self) -> None:
        """
        Construye la interfaz del módulo de bienvenida
        """
        # Mensaje de bienvenida
        welcome_label = self._create_welcome_label()
        self.add_widget(welcome_label)
        
        # Scroll con tips
        tips_scroll = self._create_tips_scroll()
        self.add_widget(tips_scroll)
    
    def _create_welcome_label(self) -> ModernLabel:
        """
        Crea el label de bienvenida
        
        Returns:
            ModernLabel: Label de bienvenida configurado
        """
        label = ModernLabel(
            text='Bienvenido a Xen!\nAqui tienes algunos tips',
            label_type='subtitle',
            size_hint_y=None,
            height=70,
            halign='center',
            valign='top'
        )
        label.color = self.theme.PURPLE
        label.text_size = (320, None)
        return label
    
    def _create_tips_scroll(self) -> ScrollView:
        """
        Crea el scrollview con tips de alimentación y ejercicio
        
        Returns:
            ScrollView: ScrollView con todos los tips
        """
        scroll = ScrollView()
        tips_layout = GridLayout(cols=1, spacing=15, size_hint_y=None, padding=10)
        tips_layout.bind(minimum_height=tips_layout.setter('height'))
        
        # Agregar tips de alimentación
        self._add_alimentation_tips(tips_layout)
        
        # Espaciador
        tips_layout.add_widget(Widget(size_hint_y=None, height=20))
        
        # Agregar tips de ejercicio
        self._add_exercise_tips(tips_layout)
        
        scroll.add_widget(tips_layout)
        return scroll
    
    def _add_alimentation_tips(self, layout: GridLayout) -> None:
        """
        Agrega tips de alimentación al layout
        
        Args:
            layout: Layout donde agregar los tips
        """
        # Título de alimentación
        alimentacion_title = ModernLabel(
            text='Tips de Alimentacion',
            label_type='subtitle',
            size_hint_y=None,
            height=40
        )
        alimentacion_title.color = self.theme.PURPLE
        alimentacion_title.text_size = (280, None)
        layout.add_widget(alimentacion_title)
        
        # Tips individuales (texto corto para pantalla móvil)
        tips_alimentacion = [
            "Desayuna temprano",
            "Bebe 8 vasos de agua",
            "Come frutas y verduras",
            "Frutos secos como snack",
            "Consume proteinas magras"
        ]
        
        for tip in tips_alimentacion:
            tip_label = self._create_tip_label(tip)
            layout.add_widget(tip_label)
    
    def _add_exercise_tips(self, layout: GridLayout) -> None:
        """
        Agrega tips de ejercicio al layout
        
        Args:
            layout: Layout donde agregar los tips
        """
        # Título de ejercicio
        ejercicio_title = ModernLabel(
            text='Tips de Ejercicio',
            label_type='subtitle',
            size_hint_y=None,
            height=40
        )
        ejercicio_title.color = self.theme.PINK_DARK
        ejercicio_title.text_size = (280, None)
        layout.add_widget(ejercicio_title)
        
        # Tips individuales (texto corto para pantalla móvil)
        tips_ejercicio = [
            "30 min de ejercicio diario",
            "10 min de estiramiento",
            "Alterna cardio y fuerza",
            "Ejercitate por la manana",
            "Metas realistas y claras"
        ]
        
        for tip in tips_ejercicio:
            tip_label = self._create_tip_label(tip)
            layout.add_widget(tip_label)
    
    def _create_tip_label(self, text: str) -> BoxLayout:
        """
        Crea una tarjeta individual para un tip
        
        Args:
            text: Texto del tip
            
        Returns:
            BoxLayout: Tarjeta del tip configurada
        """
        # Contenedor con fondo
        card = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            padding=10
        )
        
        # Fondo de la tarjeta
        with card.canvas.before:
            Color(*self.theme.BG_CARD)
            card_bg = RoundedRectangle(
                size=card.size,
                pos=card.pos,
                radius=[AppConfig.BORDER_RADIUS_SMALL]
            )
        
        def update_bg(*args):
            card_bg.pos = card.pos
            card_bg.size = card.size
        
        card.bind(pos=update_bg, size=update_bg)
        
        # Label del tip
        label = ModernLabel(
            text=text,
            label_type='small',
            halign='left',
            valign='middle'
        )
        label.text_size = (300, None)
        
        card.add_widget(label)
        return card