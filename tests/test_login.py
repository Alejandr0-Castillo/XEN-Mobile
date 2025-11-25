"""
Pruebas para la pantalla de Login
"""
import pytest
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

# Mock para simular el screen manager
class MockScreenManager:
    def __init__(self):
        self.current = 'login'
    
    def set_current(self, screen):
        self.current = screen

class TestLoginScreen:
    """Pruebas de la pantalla de login"""
    
    def test_login_screen_initialization(self, data_manager):
        """Prueba que la pantalla de login se inicialice correctamente"""
        from screens.login_screen import LoginScreen
        
        screen = LoginScreen(data_manager)
        assert screen.data_manager == data_manager
        assert hasattr(screen, 'username_input')
        assert hasattr(screen, 'password_input')
        
    def test_login_successful_navigation(self, data_manager, registered_user):
        """Prueba navegación exitosa después del login"""
        from screens.login_screen import LoginScreen
        
        screen = LoginScreen(data_manager)
        screen.manager = MockScreenManager()
        
        # Configurar datos de prueba
        screen.username_input = TextInput()
        screen.password_input = TextInput()
        screen.username_input.text = registered_user['username']
        screen.password_input.text = registered_user['password']
        
        # Simular login
        screen.login(None)
        
        # Verificar que navegó a la pantalla principal
        assert screen.manager.current == 'main'
        
    def test_login_invalid_credentials(self, data_manager):
        """Prueba login con credenciales inválidas"""
        from screens.login_screen import LoginScreen
        
        screen = LoginScreen(data_manager)
        screen.manager = MockScreenManager()
        
        screen.username_input = TextInput()
        screen.password_input = TextInput()
        screen.username_input.text = 'usuario_inexistente'
        screen.password_input.text = 'password_incorrecto'
        
        # Mock del show_popup para capturar el error
        popup_called = False
        popup_message = ""
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        screen.show_popup = mock_show_popup
        
        screen.login(None)
        
        assert popup_called == True
        assert 'no encontrado' in popup_message or 'incorrecta' in popup_message
        
    def test_empty_fields_validation(self, data_manager):
        """Prueba validación de campos vacíos"""
        from screens.login_screen import LoginScreen
        
        screen = LoginScreen(data_manager)
        screen.manager = MockScreenManager()
        
        screen.username_input = TextInput()
        screen.password_input = TextInput()
        screen.username_input.text = ''
        screen.password_input.text = ''
        
        popup_called = False
        popup_message = ""
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        screen.show_popup = mock_show_popup
        
        screen.login(None)
        
        assert popup_called == True
        assert 'completa el campo' in popup_message
        
    def test_navigation_to_register(self, data_manager):
        """Prueba navegación a pantalla de registro"""
        from screens.login_screen import LoginScreen
        
        screen = LoginScreen(data_manager)
        screen.manager = MockScreenManager()
        
        screen.go_to_register(None)
        
        assert screen.manager.current == 'register'