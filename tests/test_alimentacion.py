"""
Pruebas para el módulo de Alimentación
"""
import pytest
from kivy.uix.textinput import TextInput

class TestAlimentacionModule:
    """Pruebas del módulo de alimentación"""
    
    def test_alimentacion_module_initialization(self, data_manager, registered_user):
        """Prueba que el módulo de alimentación se inicialice correctamente"""
        from screens.modules.alimentacion_module import AlimentacionModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = AlimentacionModule(data_manager)
        
        assert module.data_manager == data_manager
        assert hasattr(module, 'alimento_input')
        assert hasattr(module, 'cantidad_input')
        assert hasattr(module, 'calorias_input')
        assert hasattr(module, 'proteinas_input')
        assert hasattr(module, 'resumen_label')
        
    def test_add_food_with_valid_data(self, data_manager, registered_user):
        """Prueba agregar alimento con datos válidos"""
        from screens.modules.alimentacion_module import AlimentacionModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        module = AlimentacionModule(data_manager)
        
        # Configurar datos de prueba
        module.alimento_input = TextInput()
        module.cantidad_input = TextInput()
        module.calorias_input = TextInput()
        module.proteinas_input = TextInput()
        
        module.alimento_input.text = 'Pechuga de pollo'
        module.cantidad_input.text = '200'
        module.calorias_input.text = '330'
        module.proteinas_input.text = '62'
        
        popup_called = False
        
        def mock_show_popup(title, message):
            nonlocal popup_called
            popup_called = True
            
        module.show_popup = mock_show_popup
        
        # Mock para simular la actualización de la lista
        load_called = False
        def mock_load_alimentacion():
            nonlocal load_called
            load_called = True
            
        module.load_alimentacion = mock_load_alimentacion
        
        module.add_alimento(None)
        
        # Verificar que se guardó el alimento
        user_data = data_manager.get_current_user_data()
        assert len(user_data['alimentacion']) == 1
        assert user_data['alimentacion'][0]['alimento'] == 'Pechuga de pollo'
        assert user_data['alimentacion'][0]['cantidad'] == 200.0
        assert user_data['alimentacion'][0]['calorias'] == 330.0
        assert user_data['alimentacion'][0]['proteinas'] == 62.0
        
        assert load_called == True
        assert popup_called == False  # No debería mostrar error
        
    def test_calories_calculation(self, data_manager, registered_user):
        """Prueba cálculo automático de calorías totales"""
        from screens.modules.alimentacion_module import AlimentacionModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        
        # Agregar algunos alimentos
        user_data = data_manager.get_current_user_data()
        user_data['alimentacion'] = [
            {'alimento': 'Pollo', 'cantidad': 200, 'calorias': 330, 'proteinas': 62},
            {'alimento': 'Arroz', 'cantidad': 150, 'calorias': 195, 'proteinas': 4},
            {'alimento': 'Manzana', 'cantidad': 100, 'calorias': 52, 'proteinas': 0}
        ]
        data_manager.update_user_data('alimentacion', user_data['alimentacion'])
        
        module = AlimentacionModule(data_manager)
        module.load_alimentacion()
        
        # Verificar que calculó correctamente las calorías totales
        total_calories = 330 + 195 + 52  # 577
        expected_text = f'Calorías totales del día: {total_calories}'
        assert module.resumen_label.text == expected_text
        
    def test_delete_food(self, data_manager, registered_user):
        """Prueba eliminar alimento del registro"""
        from screens.modules.alimentacion_module import AlimentacionModule
        
        data_manager.login_user(registered_user['username'], registered_user['password'])
        
        # Agregar un alimento primero
        user_data = data_manager.get_current_user_data()
        user_data['alimentacion'].append({
            'alimento': 'Pechuga de pollo',
            'cantidad': 200.0,
            'calorias': 330.0,
            'proteinas': 62.0
        })
        data_manager.update_user_data('alimentacion', user_data['alimentacion'])
        
        module = AlimentacionModule(data_manager)
        
        # Verificar que hay un alimento
        initial_data = data_manager.get_current_user_data()
        assert len(initial_data['alimentacion']) == 1
        
        # Eliminar el alimento
        module.delete_alimento(0)
        
        # Verificar que se eliminó
        final_data = data_manager.get_current_user_data()
        assert len(final_data['alimentacion']) == 0