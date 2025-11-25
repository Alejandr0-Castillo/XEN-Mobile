"""
Módulo de gestión de rutinas de ejercicio
Diseño moderno con colores personalizados
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle

from screens.base_screen import BaseScreen
from utils.theme import Theme, AppConfig
from utils.widgets import ModernTextInput, ModernButton, ModernLabel


class RutinaModule(BoxLayout, BaseScreen):
    """
    Módulo para gestionar rutinas de ejercicio
    """
    
    def __init__(self, data_manager, **kwargs):
        """
        Inicializa el módulo de rutinas
        
        Args:
            data_manager: Gestor de datos de la aplicación
        """
        super().__init__(**kwargs)
        self.data_manager = data_manager
        self.theme = Theme()
        self.orientation = 'vertical'
        self.padding = AppConfig.PADDING_MEDIUM
        self.spacing = 15
        self.build_ui()
    
    def build_ui(self) -> None:
        """
        Construye la interfaz del módulo de rutinas
        """
        # Título
        title = self._create_title()
        self.add_widget(title)
        
        # Formulario para nueva rutina
        form_layout = self._create_form_layout()
        self.add_widget(form_layout)
        
        # Botón agregar
        add_btn = self._create_add_button()
        self.add_widget(add_btn)
        
        # Lista de rutinas
        self.rutinas_scroll = self._create_rutinas_scroll()
        self.add_widget(self.rutinas_scroll)
        
        # Cargar rutinas existentes
        self.load_rutinas()
    
    def _create_title(self) -> ModernLabel:
        """
        Crea el título del módulo
        
        Returns:
            ModernLabel: Título configurado
        """
        title = ModernLabel(
            text='Gestion de Rutinas',
            label_type='title',
            size_hint_y=None,
            height=50
        )
        title.color = self.theme.PURPLE
        title.text_size = (280, None)
        return title
    
    def _create_form_layout(self) -> GridLayout:
        """
        Crea el layout del formulario
        
        Returns:
            GridLayout: Formulario configurado
        """
        form_layout = GridLayout(cols=2, spacing=12, size_hint_y=None, height=230, padding=5)
        
        # Campos del formulario
        fields = [
            ('Ejercicio:', 'ejercicio_input', False),
            ('Series:', 'series_input', True),
            ('Repeticiones:', 'repeticiones_input', True),
            ('Peso (kg):', 'peso_input', True)
        ]
        
        for label_text, attr_name, is_numeric in fields:
            form_layout.add_widget(self._create_form_label(label_text))
            input_field = self._create_form_input(attr_name, is_numeric)
            setattr(self, attr_name, input_field)
            form_layout.add_widget(input_field)
        
        return form_layout
    
    def _create_form_label(self, text: str) -> ModernLabel:
        """
        Crea un label para el formulario
        
        Args:
            text: Texto del label
            
        Returns:
            ModernLabel: Label configurado
        """
        label = ModernLabel(
            text=text,
            label_type='small',
            size_hint_x=0.4,
            halign='left'
        )
        label.text_size = (100, None)
        return label
    
    def _create_form_input(self, attr_name: str, is_numeric: bool) -> ModernTextInput:
        """
        Crea un campo de entrada para el formulario
        
        Args:
            attr_name: Nombre del atributo
            is_numeric: Si acepta solo números
            
        Returns:
            ModernTextInput: Campo de entrada configurado
        """
        input_filter = 'int' if is_numeric else None
        if attr_name == 'peso_input':
            input_filter = 'float'
            
        return ModernTextInput(
            hint_text='',
            input_filter=input_filter
        )
    
    def _create_add_button(self) -> ModernButton:
        """
        Crea el botón para agregar ejercicio
        
        Returns:
            ModernButton: Botón configurado
        """
        btn = ModernButton(
            text='Agregar Ejercicio',
            button_type='success'
        )
        btn.bind(on_press=self.add_ejercicio)
        return btn
    
    def _create_rutinas_scroll(self) -> ScrollView:
        """
        Crea el scrollview para la lista de rutinas
        
        Returns:
            ScrollView: ScrollView configurado
        """
        scroll = ScrollView()
        self.rutinas_layout = GridLayout(cols=1, spacing=5, size_hint_y=None)
        self.rutinas_layout.bind(minimum_height=self.rutinas_layout.setter('height'))
        scroll.add_widget(self.rutinas_layout)
        return scroll
    
    def add_ejercicio(self, instance) -> None:
        """
        Agrega un nuevo ejercicio a la rutina
        
        Args:
            instance: Instancia del botón
        """
        ejercicio = self.ejercicio_input.text.strip()
        series = self.series_input.text.strip()
        repeticiones = self.repeticiones_input.text.strip()
        peso = self.peso_input.text.strip()
        
        # Validar campos obligatorios
        if not self.validate_required_fields(
            [ejercicio, series, repeticiones], 
            ['Ejercicio', 'Series', 'Repeticiones']
        ):
            return
        
        try:
            # Crear objeto de rutina
            rutina_data = {
                'ejercicio': ejercicio,
                'series': int(series),
                'repeticiones': int(repeticiones),
                'peso': float(peso) if peso else 0.0
            }
            
            # Guardar en datos del usuario
            user_data = self.data_manager.get_current_user_data()
            if user_data:
                user_data['rutinas'].append(rutina_data)
                success = self.data_manager.update_user_data('rutinas', user_data['rutinas'])
                
                if success:
                    self._clear_form()
                    self.load_rutinas()
                else:
                    self.show_popup("Error", "No se pudo guardar la rutina")
            
        except ValueError as e:
            self.show_popup("Error", "Por favor ingresa valores numéricos válidos")
    
    def _clear_form(self) -> None:
        """
        Limpia los campos del formulario
        """
        self.ejercicio_input.text = ''
        self.series_input.text = ''
        self.repeticiones_input.text = ''
        self.peso_input.text = ''
    
    def load_rutinas(self) -> None:
        """
        Carga y muestra las rutinas del usuario
        """
        self.rutinas_layout.clear_widgets()
        user_data = self.data_manager.get_current_user_data()
        
        if user_data and user_data['rutinas']:
            for i, rutina in enumerate(user_data['rutinas']):
                rutina_widget = self._create_rutina_widget(rutina, i)
                self.rutinas_layout.add_widget(rutina_widget)
    
    def _create_rutina_widget(self, rutina: dict, index: int) -> BoxLayout:
        """
        Crea un widget para mostrar una rutina individual
        
        Args:
            rutina: Datos de la rutina
            index: Índice de la rutina
            
        Returns:
            BoxLayout: Widget de rutina configurado
        """
        rutina_widget = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            padding=10,
            spacing=8
        )
        
        # Fondo de la tarjeta
        with rutina_widget.canvas.before:
            Color(*self.theme.BG_CARD)
            rutina_bg = RoundedRectangle(
                size=rutina_widget.size,
                pos=rutina_widget.pos,
                radius=[AppConfig.BORDER_RADIUS_SMALL]
            )
        
        def update_bg(*args):
            rutina_bg.pos = rutina_widget.pos
            rutina_bg.size = rutina_widget.size
        
        rutina_widget.bind(pos=update_bg, size=update_bg)
        
        # Texto informativo
        info_text = f"{rutina['ejercicio']} - {rutina['series']}x{rutina['repeticiones']}"
        if rutina['peso'] > 0:
            info_text += f" ({rutina['peso']}kg)"
        
        rutina_label = ModernLabel(
            text=info_text,
            label_type='small',
            halign='left',
            valign='middle'
        )
        rutina_label.text_size = (180, None)
        
        # Botón eliminar
        delete_btn = ModernButton(
            text='X',
            button_type='danger',
            size_hint_x=None,
            width=40
        )
        delete_btn.bind(on_press=lambda x: self.delete_rutina(index))
        
        rutina_widget.add_widget(rutina_label)
        rutina_widget.add_widget(delete_btn)
        
        return rutina_widget
    
    def delete_rutina(self, index: int) -> None:
        """
        Elimina una rutina específica
        
        Args:
            index (int): Índice de la rutina a eliminar
        """
        user_data = self.data_manager.get_current_user_data()
        if user_data and 0 <= index < len(user_data['rutinas']):
            user_data['rutinas'].pop(index)
            success = self.data_manager.update_user_data('rutinas', user_data['rutinas'])
            
            if success:
                self.load_rutinas()
            else:
                self.show_popup("Error", "No se pudo eliminar la rutina")