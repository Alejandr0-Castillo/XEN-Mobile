"""
Módulo de registro y seguimiento de alimentación
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView

from screens.base_screen import BaseScreen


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
        self.orientation = 'vertical'
        self.padding = 20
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
    
    def _create_title(self) -> Label:
        """
        Crea el título del módulo
        
        Returns:
            Label: Título configurado
        """
        return Label(
            text='Registro de Alimentación',
            font_size='24sp',
            size_hint_y=None,
            height='50dp',
            color=(1, 1, 1, 1)
        )
    
    def _create_form_layout(self) -> GridLayout:
        """
        Crea el layout del formulario de alimentos
        
        Returns:
            GridLayout: Formulario configurado
        """
        form_layout = GridLayout(cols=2, spacing=10, size_hint_y=None, height='200dp')
        
        # Campos del formulario
        fields = [
            ('Alimento:', 'alimento_input', False),
            ('Cantidad (g):', 'cantidad_input', True),
            ('Calorías:', 'calorias_input', True),
            ('Proteínas (g):', 'proteinas_input', True)
        ]
        
        for label_text, attr_name, is_numeric in fields:
            form_layout.add_widget(self._create_form_label(label_text))
            input_field = self._create_form_input(attr_name, is_numeric)
            setattr(self, attr_name, input_field)
            form_layout.add_widget(input_field)
        
        return form_layout
    
    def _create_form_label(self, text: str) -> Label:
        """
        Crea un label para el formulario
        
        Args:
            text (str): Texto del label
            
        Returns:
            Label: Label configurado
        """
        return Label(
            text=text,
            size_hint_x=0.3,
            color=(1, 1, 1, 1)
        )
    
    def _create_form_input(self, attr_name: str, is_numeric: bool) -> TextInput:
        """
        Crea un campo de entrada para el formulario
        
        Args:
            attr_name (str): Nombre del atributo
            is_numeric (bool): Si acepta solo números
            
        Returns:
            TextInput: Campo de entrada configurado
        """
        input_filter = 'float' if is_numeric else None
        
        return TextInput(
            multiline=False,
            input_filter=input_filter,
            background_color=(0.25, 0.25, 0.25, 1),
            foreground_color=(1, 1, 1, 1)
        )
    
    def _create_add_button(self) -> Button:
        """
        Crea el botón para agregar alimento
        
        Returns:
            Button: Botón configurado
        """
        btn = Button(
            text='Agregar Alimento',
            size_hint_y=None,
            height='48dp',
            background_color=(0.4, 0.7, 0.4, 1)
        )
        btn.bind(on_press=self.add_alimento)
        return btn
    
    def _create_resumen_label(self) -> Label:
        """
        Crea el label de resumen de calorías
        
        Returns:
            Label: Label de resumen configurado
        """
        return Label(
            text='Calorías totales del día: 0',
            font_size='18sp',
            size_hint_y=None,
            height='40dp',
            color=(0.8, 0.6, 0.2, 1)
        )
    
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
        self.resumen_label.text = f'Calorías totales del día: {total_calorias:.0f}'
    
    def _create_alimento_widget(self, alimento: dict, index: int) -> BoxLayout:
        """
        Crea un widget para mostrar un alimento individual
        
        Args:
            alimento (dict): Datos del alimento
            index (int): Índice del alimento
            
        Returns:
            BoxLayout: Widget de alimento configurado
        """
        alimento_widget = BoxLayout(orientation='horizontal', size_hint_y=None, height='40dp')
        
        # Texto informativo
        info_text = f"{alimento['alimento']} - {alimento['cantidad']}g ({alimento['calorias']} cal)"
        if alimento['proteinas'] > 0:
            info_text += f" - {alimento['proteinas']}g prot"
        
        alimento_label = Label(
            text=info_text,
            text_size=(None, None),
            color=(1, 1, 1, 1)
        )
        
        # Botón eliminar
        delete_btn = Button(
            text='X',
            size_hint_x=None,
            width='40dp',
            background_color=(0.8, 0.3, 0.3, 1)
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