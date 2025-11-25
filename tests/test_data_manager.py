"""
Pruebas para el DataManager - Gestor de datos
"""
import pytest


class TestDataManager:
    """Pruebas del gestor de datos"""
    
    def test_user_registration(self, data_manager, sample_user_data):
        """Prueba registro exitoso de usuario"""
        success, message = data_manager.register_user(
            sample_user_data['username'],
            sample_user_data['password'], 
            sample_user_data['email']
        )
        assert success == True
        assert 'exitosamente' in message
        
    def test_duplicate_user_registration(self, data_manager, sample_user_data):
        """Prueba que no se puedan registrar usuarios duplicados"""
        # Primer registro
        data_manager.register_user(
            sample_user_data['username'],
            sample_user_data['password'],
            sample_user_data['email']
        )
        
        # Segundo registro con mismo usuario
        success, message = data_manager.register_user(
            sample_user_data['username'],
            'differentpassword',
            'different@email.com'
        )
        
        assert success == False
        assert 'ya existe' in message
        
    def test_user_login_success(self, data_manager, registered_user):
        """Prueba inicio de sesión exitoso"""
        success, message = data_manager.login_user(
            registered_user['username'],
            registered_user['password']
        )
        
        assert success == True
        assert 'exitoso' in message
        
    def test_user_login_invalid_password(self, data_manager, registered_user):
        """Prueba inicio de sesión con contraseña incorrecta"""
        success, message = data_manager.login_user(
            registered_user['username'],
            'wrongpassword'
        )
        
        assert success == False
        assert 'incorrecta' in message
        
    def test_user_login_nonexistent(self, data_manager):
        """Prueba inicio de sesión con usuario que no existe"""
        success, message = data_manager.login_user('nonexistentuser', 'anypassword')
        assert success == False
        assert 'no encontrado' in message
        
    def test_get_current_user_data(self, data_manager, registered_user):
        """Prueba obtener datos del usuario actual"""
        # Hacer login
        data_manager.login_user(registered_user['username'], registered_user['password'])
        
        # Obtener datos
        user_data = data_manager.get_current_user_data()
        assert user_data is not None
        assert 'profile' in user_data
        assert 'rutinas' in user_data
        assert 'alimentacion' in user_data
        
    def test_update_user_profile(self, data_manager, registered_user):
        """Prueba actualización del perfil de usuario"""
        # Hacer login
        data_manager.login_user(registered_user['username'], registered_user['password'])
        
        # Actualizar perfil
        profile_data = {
            'nombre': 'Usuario Test',
            'edad': 25,
            'altura': 175.5,
            'peso': 70.0,
            'objetivo': 'Ganar músculo'
        }
        
        success = data_manager.update_user_data('profile', profile_data)
        assert success == True
        
        # Verificar que se guardó
        user_data = data_manager.get_current_user_data()
        assert user_data['profile']['nombre'] == 'Usuario Test'
        assert user_data['profile']['edad'] == 25
        
    def test_add_exercise_to_routines(self, data_manager, registered_user):
        """Prueba agregar ejercicio a rutinas"""
        data_manager.login_user(registered_user['username'], registered_user['password'])
        
        # Agregar ejercicio
        exercise_data = {
            'ejercicio': 'Press banca',
            'series': 3,
            'repeticiones': 10,
            'peso': 60.0
        }
        
        user_data = data_manager.get_current_user_data()
        user_data['rutinas'].append(exercise_data)
        success = data_manager.update_user_data('rutinas', user_data['rutinas'])
        
        assert success == True
        
        # Verificar
        updated_data = data_manager.get_current_user_data()
        assert len(updated_data['rutinas']) == 1
        assert updated_data['rutinas'][0]['ejercicio'] == 'Press banca'
        
    def test_logout_user(self, data_manager, registered_user):
        """Prueba cerrar sesión de usuario"""
        data_manager.login_user(registered_user['username'], registered_user['password'])
        
        # Verificar que hay usuario logueado
        assert data_manager.get_current_username() == registered_user['username']
        
        # Logout
        data_manager.logout_user()
        
        # Verificar que no hay usuario logueado
        assert data_manager.get_current_username() is None