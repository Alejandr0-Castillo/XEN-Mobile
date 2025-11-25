"""
Pruebas para los validadores de datos
"""
import pytest
from utils.validators import Validators


class TestValidators:
    """Pruebas de las funciones de validación"""
    
    def test_validate_email_valid(self):
        """Prueba validación de email válido"""
        valid, message = Validators.validate_email('test@example.com')
        assert valid == True
        assert 'válido' in message
        
    def test_validate_email_invalid(self):
        """Prueba validación de email inválido"""
        valid, message = Validators.validate_email('invalid-email')
        assert valid == False
        assert 'inválido' in message
        
    def test_validate_email_empty(self):
        """Prueba validación de email vacío"""
        valid, message = Validators.validate_email('')
        assert valid == False
        assert 'vacío' in message
        
    def test_validate_password_valid(self):
        """Prueba validación de contraseña válida"""
        valid, message = Validators.validate_password('secure123', min_length=6)
        assert valid == True
        
    def test_validate_password_short(self):
        """Prueba validación de contraseña muy corta"""
        valid, message = Validators.validate_password('123', min_length=6)
        assert valid == False
        assert 'al menos' in message
        
    def test_validate_username_valid(self):
        """Prueba validación de usuario válido"""
        valid, message = Validators.validate_username('user_123', min_length=3)
        assert valid == True
        
    def test_validate_username_invalid_chars(self):
        """Prueba validación de usuario con caracteres inválidos"""
        valid, message = Validators.validate_username('user@invalid')
        assert valid == False
        assert 'solo puede contener' in message
        
    def test_validate_numeric_value_int_valid(self):
        """Prueba validación de valor entero válido"""
        valid, message = Validators.validate_numeric_value('25', 'int')
        assert valid == True
        
    def test_validate_numeric_value_float_valid(self):
        """Prueba validación de valor decimal válido"""
        valid, message = Validators.validate_numeric_value('25.5', 'float')
        assert valid == True
        
    def test_validate_numeric_value_invalid(self):
        """Prueba validación de valor no numérico"""
        valid, message = Validators.validate_numeric_value('not_a_number', 'float')
        assert valid == False