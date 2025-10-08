"""
Clase base para pantallas con funcionalidades comunes
"""

from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.label import Label


class BaseScreen(Screen):
    """
    Pantalla base que proporciona funcionalidades comunes
    """
    
    def show_popup(self, title: str, message: str, size_hint: tuple = (0.8, 0.4)) -> None:
        """
        Muestra un popup con un mensaje
        
        Args:
            title (str): Título del popup
            message (str): Mensaje a mostrar
            size_hint (tuple): Tamaño del popup
        """
        popup = Popup(
            title=title,
            content=Label(
                text=message, 
                color=(1, 1, 1, 1),
                text_size=(None, None),
                halign='center',
                valign='middle'
            ),
            size_hint=size_hint
        )
        popup.content.bind(size=popup.content.setter('text_size'))
        popup.open()
    
    def validate_required_fields(self, fields: list, field_names: list) -> bool:
        """
        Valida que los campos requeridos no estén vacíos
        
        Args:
            fields (list): Lista de campos a validar (pueden ser TextInput o strings)
            field_names (list): Nombres de los campos para el mensaje de error
            
        Returns:
            bool: True si todos los campos están llenos
        """
        for i, field in enumerate(fields):
            # Si es un TextInput, acceder a su propiedad text
            if hasattr(field, 'text'):
                field_value = field.text.strip()
            else:
                # Si ya es un string, usarlo directamente
                field_value = str(field).strip()
            
            if not field_value:
                self.show_popup("Error", f"Por favor completa el campo: {field_names[i]}")
                return False
        return True