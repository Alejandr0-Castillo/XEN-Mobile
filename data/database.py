"""
Módulo de gestión de datos para la aplicación Xen
Maneja la persistencia de datos de usuarios, rutinas y alimentación
"""

import json
import os
from typing import Dict, Tuple, Optional, Any


class DataManager:
    """
    Gestor de datos para la aplicación Xen
    
    Responsabilidades:
    - Manejar la persistencia de datos en archivo JSON
    - Gestionar usuarios y sus datos
    - Proporcionar operaciones CRUD para rutinas y alimentación
    """
    
    def __init__(self, data_file: str = 'user_data.json'):
        """
        Inicializa el gestor de datos
        
        Args:
            data_file (str): Ruta del archivo de datos
        """
        self.data_file = data_file
        self.data: Dict[str, Any] = {}
        self.load_data()
    
    def load_data(self) -> None:
        """
        Carga los datos desde el archivo JSON o crea estructura inicial
        """
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.data = json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error cargando datos: {e}")
                self._initialize_default_data()
        else:
            self._initialize_default_data()
    
    def _initialize_default_data(self) -> None:
        """
        Inicializa la estructura de datos por defecto
        """
        self.data = {
            'users': {},
            'current_user': None
        }
        self.save_data()
    
    def save_data(self) -> bool:
        """
        Guarda los datos en el archivo JSON
        
        Returns:
            bool: True si se guardó correctamente, False en caso contrario
        """
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)
            return True
        except IOError as e:
            print(f"Error guardando datos: {e}")
            return False
    
    def register_user(self, username: str, password: str, email: str = '') -> Tuple[bool, str]:
        """
        Registra un nuevo usuario en el sistema
        
        Args:
            username (str): Nombre de usuario
            password (str): Contraseña
            email (str): Correo electrónico (opcional)
            
        Returns:
            Tuple[bool, str]: (éxito, mensaje)
        """
        if username in self.data['users']:
            return False, "Usuario ya existe"
        
        # Crear estructura de datos del usuario - completamente vacío
        self.data['users'][username] = {
            'password': password,
            'email': email,  # Opcional, puede estar vacío
            'profile': {
                'nombre': '',
                'altura': 0.0,
                'peso': 0.0,
                'objetivo': '',
                'photo_path': None  # Sin foto de perfil inicialmente
            },
            'rutinas': [],
            'alimentacion': []
        }
        
        if self.save_data():
            return True, "Usuario registrado exitosamente"
        else:
            return False, "Error guardando datos del usuario"
    
    def login_user(self, username: str, password: str) -> Tuple[bool, str]:
        """
        Autentica un usuario en el sistema
        
        Args:
            username (str): Nombre de usuario
            password (str): Contraseña
            
        Returns:
            Tuple[bool, str]: (éxito, mensaje)
        """
        if username not in self.data['users']:
            return False, "Usuario no encontrado"
        
        if self.data['users'][username]['password'] != password:
            return False, "Contraseña incorrecta"
        
        self.data['current_user'] = username
        self.save_data()
        return True, "Login exitoso"
    
    def logout_user(self) -> None:
        """
        Cierra la sesión del usuario actual
        """
        self.data['current_user'] = None
        self.save_data()
    
    def delete_user(self) -> Tuple[bool, str]:
        """
        Elimina la cuenta del usuario actual y todos sus datos
        
        Returns:
            Tuple[bool, str]: (éxito, mensaje)
        """
        if not self.data['current_user']:
            return False, "No hay usuario autenticado"
        
        username = self.data['current_user']
        
        # Eliminar el usuario del diccionario
        if username in self.data['users']:
            del self.data['users'][username]
        
        # Cerrar sesión
        self.data['current_user'] = None
        
        # Guardar cambios
        if self.save_data():
            return True, "Cuenta eliminada exitosamente"
        else:
            return False, "Error al eliminar la cuenta"
    
    def get_current_user_data(self) -> Optional[Dict[str, Any]]:
        """
        Obtiene los datos del usuario actualmente autenticado
        
        Returns:
            Optional[Dict]: Datos del usuario o None si no hay usuario autenticado
        """
        if self.data['current_user']:
            return self.data['users'][self.data['current_user']]
        return None
    
    def update_user_data(self, section: str, data: Any) -> bool:
        """
        Actualiza una sección específica de los datos del usuario
        
        Args:
            section (str): Sección a actualizar ('profile', 'rutinas', 'alimentacion')
            data (Any): Nuevos datos para la sección
            
        Returns:
            bool: True si se actualizó correctamente
        """
        if self.data['current_user']:
            self.data['users'][self.data['current_user']][section] = data
            return self.save_data()
        return False
    
    def get_current_username(self) -> Optional[str]:
        """
        Obtiene el nombre de usuario actual
        
        Returns:
            Optional[str]: Nombre de usuario o None
        """
        return self.data.get('current_user')