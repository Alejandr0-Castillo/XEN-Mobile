"""
Pruebas para el módulo de Perfil
"""
import pytest
from kivy.uix.textinput import TextInput

class TestPerfilModule:
    """Pruebas del módulo de perfil"""
    
    def test_perfil_module_initialization(self, data_manager, registered_user):
        """Prueba que el módulo de perfil se inicialice correctamente"""
        from screens.modules.perfil_module import PerfilModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = PerfilModule(data_manager)
        
        assert module.data_manager == data_manager
        assert hasattr(module, 'nombre_input')
        assert hasattr(module, 'edad_input')
        assert hasattr(module, 'altura_input')
        assert hasattr(module, 'peso_input')
        assert hasattr(module, 'objetivo_input')
        assert hasattr(module, 'imc_label')
        
    def test_load_existing_profile(self, data_manager, registered_user):
        """Prueba cargar perfil existente"""
        from screens.modules.perfil_module import PerfilModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        
        # Guardar un perfil primero
        profile_data = {
            'nombre': 'Juan Pérez',
            'edad': 25,
            'altura': 175.5,
            'peso': 70.0,
            'objetivo': 'Ganar músculo'
        }
        data_manager.update_user_data('profile', profile_data)
        
        module = PerfilModule(data_manager)
        module.load_profile()
        
        # Verificar que cargó los datos correctamente
        assert module.nombre_input.text == 'Juan Pérez'
        assert module.edad_input.text == '25'
        assert module.altura_input.text == '175.5'
        assert module.peso_input.text == '70.0'
        assert module.objetivo_input.text == 'Ganar músculo'
        
    def test_save_profile(self, data_manager, registered_user):
        """Prueba guardar perfil de usuario"""
        from screens.modules.perfil_module import PerfilModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = PerfilModule(data_manager)
        
        # Configurar datos de prueba
        module.nombre_input = TextInput()
        module.edad_input = TextInput()
        module.altura_input = TextInput()
        module.peso_input = TextInput()
        module.objetivo_input = TextInput()
        
        module.nombre_input.text = 'María García'
        module.edad_input.text = '30'
        module.altura_input.text = '165.0'
        module.peso_input.text = '58.5'
        module.objetivo_input.text = 'Mantenerse en forma'
        
        popup_called = False
        popup_message = ""
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        module.show_popup = mock_show_popup
        
        module.save_profile(None)
        
        # Verificar que se guardó el perfil
        user_data = data_manager.get_current_user_data()
        assert user_data['profile']['nombre'] == 'María García'
        assert user_data['profile']['edad'] == 30
        assert user_data['profile']['altura'] == 165.0
        assert user_data['profile']['peso'] == 58.5
        assert user_data['profile']['objetivo'] == 'Mantenerse en forma'
        
        assert popup_called == True
        assert 'correctamente' in popup_message
        
    def test_bmi_calculation(self, data_manager, registered_user):
        """Prueba cálculo automático de IMC"""
        from screens.modules.perfil_module import PerfilModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = PerfilModule(data_manager)
        
        # Configurar datos para IMC
        module.altura_input = TextInput()
        module.peso_input = TextInput()
        module.imc_label = type('MockLabel', (), {'text': ''})()
        
        # Peso: 70kg, Altura: 175cm (1.75m)
        module.altura_input.text = '175'
        module.peso_input.text = '70'
        
        module.calculate_imc()
        
        # IMC esperado: 70 / (1.75 * 1.75) = 22.86 (Normal)
        assert '22.9' in module.imc_label.text
        assert 'Normal' in module.imc_label.text
        
    def test_bmi_categories(self, data_manager, registered_user):
        """Prueba categorías de IMC"""
        from screens.modules.perfil_module import PerfilModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = PerfilModule(data_manager)
        
        # Test bajo peso
        assert module._get_imc_categoria(17.0) == "Bajo peso"
        
        # Test normal
        assert module._get_imc_categoria(22.0) == "Normal"
        
        # Test sobrepeso
        assert module._get_imc_categoria(27.0) == "Sobrepeso"
        
        # Test obesidad
        assert module._get_imc_categoria(32.0) == "Obesidad"
        
    def test_invalid_numeric_data(self, data_manager, registered_user):
        """Prueba manejo de datos numéricos inválidos"""
        from screens.modules.perfil_module import PerfilModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = PerfilModule(data_manager)
        
        module.nombre_input = TextInput()
        module.edad_input = TextInput()
        module.altura_input = TextInput()
        module.peso_input = TextInput()
        module.objetivo_input = TextInput()
        
        # Datos inválidos
        module.edad_input.text = 'veinticinco'  # No es número
        module.altura_input.text = 'abc'
        module.peso_input.text = 'setenta'
        
        popup_called = False
        popup_message = ""  # CORREGIDO: Variable definida
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        module.show_popup = mock_show_popup
        
        module.save_profile(None)
        
        assert popup_called == True
        assert 'numéricos válidos' in popup_message  # Ahora funciona