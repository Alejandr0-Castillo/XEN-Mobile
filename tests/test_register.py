"""
Pruebas para la pantalla de Registro
"""
import pytest
from kivy.uix.textinput import TextInput
from kivy.clock import Clock

class MockScreenManager:
    def __init__(self):
        self.current = 'register'
    
    def set_current(self, screen):
        self.current = screen

class TestRegisterScreen:
    """Pruebas de la pantalla de registro"""
    
    def test_register_screen_initialization(self, data_manager):
        """Prueba que la pantalla de registro se inicialice correctamente"""
        from screens.register_screen import RegisterScreen
        
        screen = RegisterScreen(data_manager)
        assert screen.data_manager == data_manager
        assert hasattr(screen, 'username_input')
        assert hasattr(screen, 'email_input')
        assert hasattr(screen, 'password_input')
        assert hasattr(screen, 'confirm_password_input')
        
    def test_successful_registration(self, data_manager):
        """Prueba registro exitoso de nuevo usuario"""
        from screens.register_screen import RegisterScreen
        
        screen = RegisterScreen(data_manager)
        screen.manager = MockScreenManager()
        
        # Configurar datos de prueba
        screen.username_input = TextInput()
        screen.email_input = TextInput()
        screen.password_input = TextInput()
        screen.confirm_password_input = TextInput()
        
        screen.username_input.text = 'nuevo_usuario'
        screen.email_input.text = 'nuevo@ejemplo.com'
        screen.password_input.text = 'password123'
        screen.confirm_password_input.text = 'password123'
        
        popup_called = False
        popup_message = ""
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        screen.show_popup = mock_show_popup
        
        screen.register(None)
        
        assert popup_called == True
        assert 'exitosamente' in popup_message
        
    def test_password_mismatch_validation(self, data_manager):
        """Prueba validación de contraseñas que no coinciden"""
        from screens.register_screen import RegisterScreen
        
        screen = RegisterScreen(data_manager)
        screen.manager = MockScreenManager()
        
        screen.username_input = TextInput()
        screen.email_input = TextInput()
        screen.password_input = TextInput()
        screen.confirm_password_input = TextInput()
        
        screen.username_input.text = 'usuario_test'
        screen.email_input.text = 'test@ejemplo.com'
        screen.password_input.text = 'password123'
        screen.confirm_password_input.text = 'different_password'
        
        popup_called = False
        popup_message = ""
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        screen.show_popup = mock_show_popup
        
        screen.register(None)
        
        assert popup_called == True
        assert 'no coinciden' in popup_message
        
    def test_email_validation(self, data_manager):
        """Prueba validación de formato de email"""
        from screens.register_screen import RegisterScreen
        
        screen = RegisterScreen(data_manager)
        screen.manager = MockScreenManager()
        
        screen.username_input = TextInput()
        screen.email_input = TextInput()
        screen.password_input = TextInput()
        screen.confirm_password_input = TextInput()
        
        screen.username_input.text = 'usuario_test'
        screen.email_input.text = 'email_invalido'
        screen.password_input.text = 'password123'
        screen.confirm_password_input.text = 'password123'
        
        popup_called = False
        popup_message = ""
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        screen.show_popup = mock_show_popup
        
        screen.register(None)
        
        assert popup_called == True
        assert 'email válido' in popup_message
        
    def test_empty_fields_validation(self, data_manager):
        """Prueba validación de campos vacíos en registro"""
        from screens.register_screen import RegisterScreen
        
        screen = RegisterScreen(data_manager)
        screen.manager = MockScreenManager()
        
        screen.username_input = TextInput()
        screen.email_input = TextInput()
        screen.password_input = TextInput()
        screen.confirm_password_input = TextInput()
        
        # Todos los campos vacíos
        screen.username_input.text = ''
        screen.email_input.text = ''
        screen.password_input.text = ''
        screen.confirm_password_input.text = ''
        
        popup_called = False
        popup_message = ""
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        screen.show_popup = mock_show_popup
        
        screen.register(None)
        
        assert popup_called == True
        assert 'completa el campo' in popup_message
        
    def test_navigation_back_to_login(self, data_manager):
        """Prueba navegación de vuelta al login"""
        from screens.register_screen import RegisterScreen
        
        screen = RegisterScreen(data_manager)
        screen.manager = MockScreenManager()
        
        screen.go_back(None)
        
        assert screen.manager.current == 'login'