"""
Módulo de gestión del perfil de usuario y cálculos de IMC
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

from screens.base_screen import BaseScreen


class PerfilModule(BoxLayout, BaseScreen):
    """
    Módulo para gestionar el perfil del usuario y cálculos de salud
    """
    
    def __init__(self, data_manager, **kwargs):
        """
        Inicializa el módulo de perfil
        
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
        Construye la interfaz del módulo de perfil
        """
        # Título
        title = self._create_title()
        self.add_widget(title)
        
        # Formulario de perfil
        form_layout = self._create_form_layout()
        self.add_widget(form_layout)
        
        # Botón guardar
        save_btn = self._create_save_button()
        self.add_widget(save_btn)
        
        # Información adicional (IMC)
        self.info_layout = self._create_info_layout()
        self.add_widget(self.info_layout)
        
        # Cargar perfil existente
        self.load_profile()
    
    def _create_title(self) -> Label:
        """
        Crea el título del módulo
        
        Returns:
            Label: Título configurado
        """
        return Label(
            text='Perfil de Usuario',
            font_size='24sp',
            size_hint_y=None,
            height='50dp',
            color=(1, 1, 1, 1)
        )
    
    def _create_form_layout(self) -> GridLayout:
        """
        Crea el layout del formulario de perfil
        
        Returns:
            GridLayout: Formulario configurado
        """
        form_layout = GridLayout(cols=2, spacing=10, size_hint_y=None, height='250dp')
        
        # Campos del formulario
        fields = [
            ('Nombre:', 'nombre_input', False),
            ('Edad:', 'edad_input', True),
            ('Altura (cm):', 'altura_input', True),
            ('Peso (kg):', 'peso_input', True),
            ('Objetivo:', 'objetivo_input', False)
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
        input_filter = 'int' if is_numeric and attr_name == 'edad_input' else 'float' if is_numeric else None
        
        return TextInput(
            multiline=False,
            input_filter=input_filter,
            background_color=(0.25, 0.25, 0.25, 1),
            foreground_color=(1, 1, 1, 1)
        )
    
    def _create_save_button(self) -> Button:
        """
        Crea el botón para guardar el perfil
        
        Returns:
            Button: Botón configurado
        """
        btn = Button(
            text='Guardar Perfil',
            size_hint_y=None,
            height='48dp',
            background_color=(0.4, 0.7, 0.4, 1)
        )
        btn.bind(on_press=self.save_profile)
        return btn
    
    def _create_info_layout(self) -> BoxLayout:
        """
        Crea el layout para información adicional (IMC)
        
        Returns:
            BoxLayout: Layout de información configurado
        """
        info_layout = BoxLayout(orientation='vertical', size_hint_y=None, height='100dp')
        self.imc_label = Label(
            text='IMC: No calculado', 
            font_size='16sp', 
            color=(1, 1, 1, 1)
        )
        info_layout.add_widget(self.imc_label)
        return info_layout
    
    def load_profile(self) -> None:
        """
        Carga los datos del perfil del usuario
        """
        user_data = self.data_manager.get_current_user_data()
        if user_data and user_data['profile']:
            profile = user_data['profile']
            
            # Cargar datos en los campos
            self.nombre_input.text = profile.get('nombre', '')
            self.edad_input.text = str(profile.get('edad', '')) if profile.get('edad') else ''
            self.altura_input.text = str(profile.get('altura', '')) if profile.get('altura') else ''
            self.peso_input.text = str(profile.get('peso', '')) if profile.get('peso') else ''
            self.objetivo_input.text = profile.get('objetivo', '')
            
            # Calcular IMC si hay datos suficientes
            self.calculate_imc()
    
    def save_profile(self, instance) -> None:
        """
        Guarda los datos del perfil del usuario
        
        Args:
            instance: Instancia del botón
        """
        try:
            # Recopilar datos del formulario
            profile_data = {
                'nombre': self.nombre_input.text.strip(),
                'edad': int(self.edad_input.text) if self.edad_input.text.strip() else 0,
                'altura': float(self.altura_input.text) if self.altura_input.text.strip() else 0.0,
                'peso': float(self.peso_input.text) if self.peso_input.text.strip() else 0.0,
                'objetivo': self.objetivo_input.text.strip()
            }
            
            # Guardar en el gestor de datos
            success = self.data_manager.update_user_data('profile', profile_data)
            
            if success:
                self.calculate_imc()
                self.show_popup("Éxito", "Perfil guardado correctamente")
            else:
                self.show_popup("Error", "No se pudo guardar el perfil")
                
        except ValueError as e:
            self.show_popup("Error", "Por favor ingresa valores numéricos válidos")
    
    def calculate_imc(self) -> None:
        """
        Calcula y muestra el Índice de Masa Corporal (IMC)
        """
        try:
            altura_text = self.altura_input.text.strip()
            peso_text = self.peso_input.text.strip()
            
            if altura_text and peso_text:
                altura = float(altura_text) / 100  # convertir cm a m
                peso = float(peso_text)
                
                if altura > 0 and peso > 0:
                    imc = peso / (altura ** 2)
                    categoria = self._get_imc_categoria(imc)
                    self.imc_label.text = f'IMC: {imc:.1f} ({categoria})'
                    return
            
            # Si no hay datos suficientes
            self.imc_label.text = 'IMC: No calculado'
            
        except (ValueError, ZeroDivisionError):
            self.imc_label.text = 'IMC: No calculado'
    
    def _get_imc_categoria(self, imc: float) -> str:
        """
        Determina la categoría del IMC según los estándares de la OMS
        
        Args:
            imc (float): Valor del IMC calculado
            
        Returns:
            str: Categoría del IMC
        """
        if imc < 18.5:
            return "Bajo peso"
        elif imc < 25:
            return "Normal"
        elif imc < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"