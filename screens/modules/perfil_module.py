"""
Módulo de gestión del perfil de usuario y cálculos de IMC
Diseño moderno con colores personalizados
"""

from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout

from screens.base_screen import BaseScreen
from utils.theme import Theme, AppConfig
from utils.widgets import ModernTextInput, ModernButton, ModernLabel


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
        self.theme = Theme()
        self.orientation = 'vertical'
        self.padding = AppConfig.PADDING_MEDIUM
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
    
    def _create_title(self) -> ModernLabel:
        """
        Crea el título del módulo
        
        Returns:
            ModernLabel: Título configurado
        """
        title = ModernLabel(
            text='Perfil de Usuario',
            label_type='title',
            size_hint_y=None,
            height=50
        )
        title.color = self.theme.PURPLE
        title.text_size = (280, None)
        return title
    
    def _create_form_layout(self) -> GridLayout:
        """
        Crea el layout del formulario de perfil
        
        Returns:
            GridLayout: Formulario configurado
        """
        form_layout = GridLayout(cols=2, spacing=12, size_hint_y=None, height=280, padding=5)
        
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
        input_filter = 'int' if is_numeric and attr_name == 'edad_input' else 'float' if is_numeric else None
        
        return ModernTextInput(
            hint_text='',
            input_filter=input_filter
        )
    
    def _create_save_button(self) -> ModernButton:
        """
        Crea el botón para guardar el perfil
        
        Returns:
            ModernButton: Botón configurado
        """
        btn = ModernButton(
            text='Guardar Perfil',
            button_type='success'
        )
        btn.bind(on_press=self.save_profile)
        return btn
    
    def _create_info_layout(self) -> BoxLayout:
        """
        Crea el layout para información adicional (IMC)
        
        Returns:
            BoxLayout: Layout de información configurado
        """
        info_layout = BoxLayout(orientation='vertical', size_hint_y=None, height=100)
        self.imc_label = ModernLabel(
            text='IMC: No calculado',
            label_type='subtitle'
        )
        self.imc_label.color = self.theme.PINK_DARK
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