"""
Módulo de registro y seguimiento de alimentación
Diseño moderno con colores personalizados
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.graphics import Color, RoundedRectangle

from screens.base_screen import BaseScreen
from utils.theme import Theme, AppConfig
from utils.widgets import ModernTextInput, ModernButton, ModernLabel


class AlimentacionModule(BoxLayout, BaseScreen):
    """
    Módulo para gestionar el registro de alimentación y calorías
    """
    
    def __init__(self, data_manager, **kwargs):
        """
        Inicializa el módulo de alimentación
        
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
        Construye la interfaz del módulo de alimentación
        """
        # Título
        title = self._create_title()
        self.add_widget(title)
        
        # Formulario para nuevo alimento
        form_layout = self._create_form_layout()
        self.add_widget(form_layout)
        
        # Botón agregar
        add_btn = self._create_add_button()
        self.add_widget(add_btn)
        
        # Resumen de calorías
        self.resumen_label = self._create_resumen_label()
        self.add_widget(self.resumen_label)
        
        # Lista de alimentos
        self.alimentos_scroll = self._create_alimentos_scroll()
        self.add_widget(self.alimentos_scroll)
        
        # Cargar alimentación existente
        self.load_alimentacion()
    
    def _create_title(self) -> ModernLabel:
        """
        Crea el título del módulo
        
        Returns:
            ModernLabel: Título configurado
        """
        title = ModernLabel(
            text='Registro de Alimentacion',
            label_type='title',
            size_hint_y=None,
            height=50
        )
        title.color = self.theme.PURPLE
        title.text_size = (280, None)
        return title
    
    def _create_form_layout(self) -> GridLayout:
        """
        Crea el layout del formulario de alimentos
        
        Returns:
            GridLayout: Formulario configurado
        """
        form_layout = GridLayout(cols=2, spacing=12, size_hint_y=None, height=230, padding=5)
        
        # Campos del formulario
        fields = [
            ('Alimento:', 'alimento_input', False),
            ('Cantidad (g):', 'cantidad_input', True),
            ('Calorias:', 'calorias_input', True),
            ('Proteinas (g):', 'proteinas_input', True)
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
        input_filter = 'float' if is_numeric else None
        
        return ModernTextInput(
            hint_text='',
            input_filter=input_filter
        )
    
    def _create_add_button(self) -> ModernButton:
        """
        Crea el botón para agregar alimento
        
        Returns:
            ModernButton: Botón configurado
        """
        btn = ModernButton(
            text='Agregar Alimento',
            button_type='success'
        )
        btn.bind(on_press=self.add_alimento)
        return btn
    
    def _create_resumen_label(self) -> ModernLabel:
        """
        Crea el label de resumen de calorías
        
        Returns:
            ModernLabel: Label de resumen configurado
        """
        label = ModernLabel(
            text='Calorias totales del dia: 0',
            label_type='subtitle',
            size_hint_y=None,
            height=45
        )
        label.color = self.theme.PINK_DARK
        label.text_size = (280, None)
        return label
    
    def _create_alimentos_scroll(self) -> ScrollView:
        """
        Crea el scrollview para la lista de alimentos
        
        Returns:
            ScrollView: ScrollView configurado
        """
        scroll = ScrollView()
        self.alimentos_layout = GridLayout(cols=1, spacing=5, size_hint_y=None)
        self.alimentos_layout.bind(minimum_height=self.alimentos_layout.setter('height'))
        scroll.add_widget(self.alimentos_layout)
        return scroll
    
    def add_alimento(self, instance) -> None:
        """
        Agrega un nuevo alimento al registro
        
        Args:
            instance: Instancia del botón
        """
        alimento = self.alimento_input.text.strip()
        cantidad = self.cantidad_input.text.strip()
        calorias = self.calorias_input.text.strip()
        proteinas = self.proteinas_input.text.strip()
        
        # Validar campos obligatorios
        if not self.validate_required_fields(
            [alimento, cantidad, calorias], 
            ['Alimento', 'Cantidad', 'Calorías']
        ):
            return
        
        try:
            # Crear objeto de alimento
            alimento_data = {
                'alimento': alimento,
                'cantidad': float(cantidad),
                'calorias': float(calorias),
                'proteinas': float(proteinas) if proteinas else 0.0
            }
            
            # Guardar en datos del usuario
            user_data = self.data_manager.get_current_user_data()
            if user_data:
                user_data['alimentacion'].append(alimento_data)
                success = self.data_manager.update_user_data('alimentacion', user_data['alimentacion'])
                
                if success:
                    self._clear_form()
                    self.load_alimentacion()
                else:
                    self.show_popup("Error", "No se pudo guardar el alimento")
            
        except ValueError as e:
            self.show_popup("Error", "Por favor ingresa valores numéricos válidos")
    
    def _clear_form(self) -> None:
        """
        Limpia los campos del formulario
        """
        self.alimento_input.text = ''
        self.cantidad_input.text = ''
        self.calorias_input.text = ''
        self.proteinas_input.text = ''
    
    def load_alimentacion(self) -> None:
        """
        Carga y muestra la alimentación del usuario
        """
        self.alimentos_layout.clear_widgets()
        user_data = self.data_manager.get_current_user_data()
        
        total_calorias = 0
        
        if user_data and user_data['alimentacion']:
            for i, alimento in enumerate(user_data['alimentacion']):
                alimento_widget = self._create_alimento_widget(alimento, i)
                self.alimentos_layout.add_widget(alimento_widget)
                
                total_calorias += alimento['calorias']
        
        # Actualizar resumen
        self.resumen_label.text = f'Calorias totales del dia: {total_calorias:.0f}'
    
    def _create_alimento_widget(self, alimento: dict, index: int) -> BoxLayout:
        """
        Crea un widget para mostrar un alimento individual
        
        Args:
            alimento: Datos del alimento
            index: Índice del alimento
            
        Returns:
            BoxLayout: Widget de alimento configurado
        """
        alimento_widget = BoxLayout(
            orientation='horizontal',
            size_hint_y=None,
            height=50,
            padding=10,
            spacing=8
        )
        
        # Fondo de la tarjeta
        with alimento_widget.canvas.before:
            Color(*self.theme.BG_CARD)
            alimento_bg = RoundedRectangle(
                size=alimento_widget.size,
                pos=alimento_widget.pos,
                radius=[AppConfig.BORDER_RADIUS_SMALL]
            )
        
        def update_bg(*args):
            alimento_bg.pos = alimento_widget.pos
            alimento_bg.size = alimento_widget.size
        
        alimento_widget.bind(pos=update_bg, size=update_bg)
        
        # Texto informativo
        info_text = f"{alimento['alimento']} - {alimento['cantidad']}g ({alimento['calorias']} cal)"
        if alimento['proteinas'] > 0:
            info_text += f" - {alimento['proteinas']}g prot"
        
        alimento_label = ModernLabel(
            text=info_text,
            label_type='small',
            halign='left',
            valign='middle'
        )
        alimento_label.text_size = (180, None)
        
        # Botón eliminar
        delete_btn = ModernButton(
            text='X',
            button_type='danger',
            size_hint_x=None,
            width=40
        )
        delete_btn.bind(on_press=lambda x: self.delete_alimento(index))
        
        alimento_widget.add_widget(alimento_label)
        alimento_widget.add_widget(delete_btn)
        
        return alimento_widget
    
    def delete_alimento(self, index: int) -> None:
        """
        Elimina un alimento específico del registro
        
        Args:
            index (int): Índice del alimento a eliminar
        """
        user_data = self.data_manager.get_current_user_data()
        if user_data and 0 <= index < len(user_data['alimentacion']):
            user_data['alimentacion'].pop(index)
            success = self.data_manager.update_user_data('alimentacion', user_data['alimentacion'])
            
            if success:
                self.load_alimentacion()
            else:
                self.show_popup("Error", "No se pudo eliminar el alimento")