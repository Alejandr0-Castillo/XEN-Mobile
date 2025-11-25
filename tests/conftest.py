"""
Configuración global para pruebas
"""
import pytest
import tempfile
import os
import sys

# Agregar el directorio raíz al path para importar módulos
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

@pytest.fixture
def temp_data_file():
    """Crea un archivo temporal para pruebas de datos"""
    fd, path = tempfile.mkstemp(suffix='.json')
    yield path
    os.close(fd)
    if os.path.exists(path):
        os.unlink(path)

@pytest.fixture
def data_manager(temp_data_file):
    """Provee un DataManager limpio para cada prueba"""
    from data.database import DataManager
    return DataManager(temp_data_file)

@pytest.fixture
def sample_user_data():
    """Datos de ejemplo para usuario de prueba"""
    return {
        'username': 'testuser',
        'password': 'testpass123',
        'email': 'test@example.com'
    }

@pytest.fixture
def registered_user(data_manager, sample_user_data):
    """Usuario ya registrado en el sistema"""
    data_manager.register_user(
        sample_user_data['username'],
        sample_user_data['password'],
        sample_user_data['email']
    )
    return sample_user_data