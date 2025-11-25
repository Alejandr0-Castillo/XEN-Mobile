"""
Pruebas para el módulo de Rutinas
"""
import pytest
from kivy.uix.textinput import TextInput

# Mock para screen manager (FALTABA ESTO)
class MockScreenManager:
    def __init__(self):
        self.current = 'main'
    
    def set_current(self, screen):
        self.current = screen

class TestRutinaModule:
    """Pruebas del módulo de rutinas"""
    
    def test_rutina_module_initialization(self, data_manager, registered_user):
        """Prueba que el módulo de rutinas se inicialice correctamente"""
        from screens.modules.rutina_module import RutinaModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = RutinaModule(data_manager)
        
        assert module.data_manager == data_manager
        assert hasattr(module, 'ejercicio_input')
        assert hasattr(module, 'series_input')
        assert hasattr(module, 'repeticiones_input')
        assert hasattr(module, 'peso_input')
        
    def test_add_exercise_with_valid_data(self, data_manager, registered_user):
        """Prueba agregar ejercicio con datos válidos"""
        from screens.modules.rutina_module import RutinaModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = RutinaModule(data_manager)
        
        # Configurar datos de prueba
        module.ejercicio_input = TextInput()
        module.series_input = TextInput()
        module.repeticiones_input = TextInput()
        module.peso_input = TextInput()
        
        module.ejercicio_input.text = 'Press banca'
        module.series_input.text = '3'
        module.repeticiones_input.text = '10'
        module.peso_input.text = '60'
        
        popup_called = False
        popup_message = ""
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        module.show_popup = mock_show_popup
        
        # Mock para simular la actualización de la lista
        load_called = False
        def mock_load_rutinas():
            nonlocal load_called
            load_called = True
            
        module.load_rutinas = mock_load_rutinas
        
        module.add_ejercicio(None)
        
        # Verificar que se guardó el ejercicio
        user_data = data_manager.get_current_user_data()
        assert len(user_data['rutinas']) == 1
        assert user_data['rutinas'][0]['ejercicio'] == 'Press banca'
        assert user_data['rutinas'][0]['series'] == 3
        assert user_data['rutinas'][0]['repeticiones'] == 10
        assert user_data['rutinas'][0]['peso'] == 60.0
        
    # ... el resto del código se mantiene igual
        
    def test_add_exercise_missing_required_fields(self, data_manager, registered_user):
        """Prueba agregar ejercicio con campos obligatorios faltantes"""
        from screens.modules.rutina_module import RutinaModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = RutinaModule(data_manager)
        
        module.ejercicio_input = TextInput()
        module.series_input = TextInput()
        module.repeticiones_input = TextInput()
        module.peso_input = TextInput()
        
        # Campos obligatorios vacíos
        module.ejercicio_input.text = ''
        module.series_input.text = '3'
        module.repeticiones_input.text = '10'
        
        popup_called = False
        popup_message = ""
        
        def mock_show_popup(title, message):
            nonlocal popup_called, popup_message
            popup_called = True
            popup_message = message
            
        module.show_popup = mock_show_popup
        
        module.add_ejercicio(None)
        
        assert popup_called == True
        assert 'obligatorios' in popup_message or 'completa' in popup_message
        
    def test_delete_exercise(self, data_manager, registered_user):
        """Prueba eliminar ejercicio de la rutina"""
        from screens.modules.rutina_module import RutinaModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        
        # Agregar un ejercicio primero
        user_data = data_manager.get_current_user_data()
        user_data['rutinas'].append({
            'ejercicio': 'Press banca',
            'series': 3,
            'repeticiones': 10,
            'peso': 60.0
        })
        data_manager.update_user_data('rutinas', user_data['rutinas'])
        
        module = RutinaModule(data_manager)
        
        # Verificar que hay un ejercicio
        initial_data = data_manager.get_current_user_data()
        assert len(initial_data['rutinas']) == 1
        
        # Eliminar el ejercicio
        module.delete_rutina(0)
        
        # Verificar que se eliminó
        final_data = data_manager.get_current_user_data()
        assert len(final_data['rutinas']) == 0
        
    def test_load_rutinas_empty(self, data_manager, registered_user):
        """Prueba cargar rutinas cuando no hay ejercicios"""
        from screens.modules.rutina_module import RutinaModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = RutinaModule(data_manager)
        
        # Asegurar que no hay rutinas
        user_data = data_manager.get_current_user_data()
        user_data['rutinas'] = []
        data_manager.update_user_data('rutinas', user_data['rutinas'])
        
        # Cargar rutinas
        module.load_rutinas()
        
        # Verificar que no hay widgets en la lista
        assert len(module.rutinas_layout.children) == 0