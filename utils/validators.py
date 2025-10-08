"""
Módulo de utilidades para validación de datos
"""

import re
from typing import Union, Tuple, Optional


class Validators:
    """
    Clase con métodos estáticos para validación de datos
    """
    
    @staticmethod
    def validate_email(email: str) -> Tuple[bool, str]:
        """
        Valida el formato de un email
        
        Args:
            email (str): Email a validar
            
        Returns:
            Tuple[bool, str]: (es_válido, mensaje_error)
        """
        if not email:
            return False, "El email no puede estar vacío"
        
        # Patrón básico de validación de email
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if not re.match(pattern, email):
            return False, "Formato de email inválido"
        
        return True, "Email válido"
    
    @staticmethod
    def validate_password(password: str, min_length: int = 6) -> Tuple[bool, str]:
        """
        Valida una contraseña
        
        Args:
            password (str): Contraseña a validar
            min_length (int): Longitud mínima requerida
            
        Returns:
            Tuple[bool, str]: (es_válido, mensaje_error)
        """
        if not password:
            return False, "La contraseña no puede estar vacía"
        
        if len(password) < min_length:
            return False, f"La contraseña debe tener al menos {min_length} caracteres"
        
        return True, "Contraseña válida"
    
    @staticmethod
    def validate_username(username: str, min_length: int = 3) -> Tuple[bool, str]:
        """
        Valida un nombre de usuario
        
        Args:
            username (str): Nombre de usuario a validar
            min_length (int): Longitud mínima requerida
            
        Returns:
            Tuple[bool, str]: (es_válido, mensaje_error)
        """
        if not username:
            return False, "El usuario no puede estar vacío"
        
        if len(username) < min_length:
            return False, f"El usuario debe tener al menos {min_length} caracteres"
        
        # Solo caracteres alfanuméricos y guiones bajos
        if not re.match(r'^[a-zA-Z0-9_]+$', username):
            return False, "El usuario solo puede contener letras, números y guiones bajos"
        
        return True, "Usuario válido"
    
    @staticmethod
    def validate_numeric_value(value: str, value_type: str = 'float', 
                              min_val: Optional[float] = None, 
                              max_val: Optional[float] = None) -> Tuple[bool, str]:
        """
        Valida un valor numérico
        
        Args:
            value (str): Valor a validar
            value_type (str): Tipo de valor ('int' o 'float')
            min_val (Optional[float]): Valor mínimo permitido
            max_val (Optional[float]): Valor máximo permitido
            
        Returns:
            Tuple[bool, str]: (es_válido, mensaje_error)
        """
        if not value:
            return False, "El valor no puede estar vacío"
        
        try:
            if value_type == 'int':
                numeric_value = int(value)
            else:
                numeric_value = float(value)
            
            if min_val is not None and numeric_value < min_val:
                return False, f"El valor debe ser mayor o igual a {min_val}"
            
            if max_val is not None and numeric_value > max_val:
                return False, f"El valor debe ser menor o igual a {max_val}"
            
            return True, "Valor válido"
            
        except ValueError:
            return False, f"El valor debe ser un número {value_type} válido"