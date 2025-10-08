"""
Módulo de bienvenida con tips de alimentación y ejercicio
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView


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
        self.orientation = 'vertical'
        self.padding = 30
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
    
    def _create_welcome_label(self) -> Label:
        """
        Crea el label de bienvenida
        
        Returns:
            Label: Label de bienvenida configurado
        """
        label = Label(
            text='Bienvenido a Xen, primero que todo te dejaremos unos tips para iniciar tu día :)',
            font_size='20sp',
            text_size=(None, None),
            halign='center',
            valign='middle',
            color=(1, 1, 1, 1),
            size_hint_y=None,
            height='100dp'
        )
        label.bind(size=label.setter('text_size'))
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
        tips_layout.add_widget(Label(text='', size_hint_y=None, height='20dp'))
        
        # Agregar tips de ejercicio
        self._add_exercise_tips(tips_layout)
        
        scroll.add_widget(tips_layout)
        return scroll
    
    def _add_alimentation_tips(self, layout: GridLayout) -> None:
        """
        Agrega tips de alimentación al layout
        
        Args:
            layout (GridLayout): Layout donde agregar los tips
        """
        # Título de alimentación
        alimentacion_title = Label(
            text='Tips de Alimentación',
            font_size='18sp',
            size_hint_y=None,
            height='40dp',
            color=(0.4, 0.8, 0.4, 1)
        )
        layout.add_widget(alimentacion_title)
        
        # Tips individuales
        tips_alimentacion = [
            "🥗 Desayuna dentro de la primera hora después de despertar",
            "💧 Bebe al menos 8 vasos de agua al día",
            "🍎 Incluye frutas y verduras en cada comida",
            "🥜 Los frutos secos son excelentes snacks saludables",
            "🐟 Consume proteínas magras como pescado y pollo"
        ]
        
        for tip in tips_alimentacion:
            tip_label = self._create_tip_label(tip)
            layout.add_widget(tip_label)
    
    def _add_exercise_tips(self, layout: GridLayout) -> None:
        """
        Agrega tips de ejercicio al layout
        
        Args:
            layout (GridLayout): Layout donde agregar los tips
        """
        # Título de ejercicio
        ejercicio_title = Label(
            text='Tips de Ejercicio',
            font_size='18sp',
            size_hint_y=None,
            height='40dp',
            color=(0.8, 0.6, 0.2, 1)
        )
        layout.add_widget(ejercicio_title)
        
        # Tips individuales
        tips_ejercicio = [
            "🏃‍♂️ Haz al menos 30 minutos de ejercicio al día",
            "🧘‍♀️ Incluye 10 minutos de estiramiento en tu rutina",
            "💪 Alterna entre ejercicios de cardio y fuerza",
            "⏰ El mejor momento para ejercitarse es por la mañana",
            "🎯 Establece metas realistas y alcanzables"
        ]
        
        for tip in tips_ejercicio:
            tip_label = self._create_tip_label(tip)
            layout.add_widget(tip_label)
    
    def _create_tip_label(self, text: str) -> Label:
        """
        Crea un label individual para un tip
        
        Args:
            text (str): Texto del tip
            
        Returns:
            Label: Label del tip configurado
        """
        label = Label(
            text=text,
            font_size='14sp',
            text_size=(None, None),
            halign='left',
            valign='middle',
            color=(0.9, 0.9, 0.9, 1),
            size_hint_y=None,
            height='30dp'
        )
        label.bind(size=label.setter('text_size'))
        return label