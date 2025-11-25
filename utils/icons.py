"""
Sistema de iconos para la aplicación Xen usando iconfonts con Ionicons
Reemplaza emojis con iconos de fuente que se visualizan correctamente
"""

from typing import Dict
import iconfonts


class IconManager:
    """
    Gestor centralizado de iconos para la aplicación
    Usa iconfonts con Ionicons para iconos confiables
    """
    
    # Iconos de navegación (Ionicons)
    HOME = 'home-sharp'
    WORKOUT = 'trophy-sharp'
    NUTRITION = 'restaurant-sharp'
    PROFILE = 'person-circle-sharp'
    LOGOUT = 'logout-sharp'
    
    # Iconos de UI
    MENU = 'menu-sharp'
    CLOSE = 'close-sharp'
    BACK = 'return-down-back-sharp'
    FORWARD = 'arrow-forward-sharp'
    UP = 'chevron-up-sharp'
    DOWN = 'chevron-down-sharp'
    
    # Iconos de acciones
    ADD = 'add-sharp'
    DELETE = 'trash-sharp'
    EDIT = 'create-sharp'
    SAVE = 'checkmark-sharp'
    CANCEL = 'close-sharp'
    SEARCH = 'search-sharp'
    
    # Iconos de campos de entrada
    USER = 'person-sharp'
    LOCK = 'lock-closed-sharp'
    EMAIL = 'mail-sharp'
    PERSON = 'person-circle-sharp'
    
    # Iconos de estado
    SUCCESS = 'checkmark-circle-sharp'
    ERROR = 'close-circle-sharp'
    WARNING = 'warning-sharp'
    INFO = 'information-circle-sharp'
    
    # Icono de login
    LOGIN = 'paper-plane-sharp'
    
    # Mapeo de nombres a iconos
    ICONS_MAP = {
        'home': HOME,
        'fitness_center': WORKOUT,
        'workout': WORKOUT,
        'restaurant': NUTRITION,
        'nutrition': NUTRITION,
        'person': PROFILE,
        'profile': PROFILE,
        'logout': LOGOUT,
        'email': EMAIL,
        'user': USER,
        'lock': LOCK,
        'password': LOCK,
        'arrow_back': BACK,
        'arrow_forward': FORWARD,
        'edit': EDIT,
        'delete': DELETE,
        'add': ADD,
        'check': SAVE,
        'close': CLOSE,
        'menu': MENU,
        'login': LOGIN
    }
    
    @staticmethod
    def get_icon(icon_name: str) -> str:
        """
        Obtiene el nombre del icono correspondiente
        
        Args:
            icon_name: Nombre del icono
            
        Returns:
            str: Nombre del icono Ionicons
        """
        return IconManager.ICONS_MAP.get(icon_name.lower(), icon_name)
    
    @staticmethod
    def get_icon_text(icon_name: str) -> str:
        """
        Obtiene el texto HTML del icono para usar con iconfonts
        
        Args:
            icon_name: Nombre del icono
            
        Returns:
            str: Texto HTML del icono
        """
        icon = IconManager.get_icon(icon_name)
        return f'<ion-icon name="{icon}"></ion-icon>'
    
    @staticmethod
    def get_module_icon(module_name: str) -> str:
        """
        Obtiene el icono correspondiente a un módulo
        
        Args:
            module_name: Nombre del módulo
            
        Returns:
            str: Nombre del icono Ionicons
        """
        icons_map = {
            'bienvenida': IconManager.HOME,
            'rutina': IconManager.WORKOUT,
            'alimentacion': IconManager.NUTRITION,
            'perfil': IconManager.PROFILE,
            'logout': IconManager.LOGOUT
        }
        return icons_map.get(module_name, '')
    
    @staticmethod
    def get_module_icon_text(module_name: str) -> str:
        """
        Obtiene el texto HTML del icono para un módulo
        
        Args:
            module_name: Nombre del módulo
            
        Returns:
            str: Texto HTML del icono
        """
        icon = IconManager.get_module_icon(module_name)
        if icon:
            return f'<ion-icon name="{icon}"></ion-icon>'
        return ''
    
    @staticmethod
    def get_module_text(module_name: str) -> str:
        """
        Obtiene el texto descriptivo de un módulo
        
        Args:
            module_name: Nombre del módulo
            
        Returns:
            str: Texto del módulo
        """
        text_map = {
            'bienvenida': 'Inicio',
            'rutina': 'Rutinas',
            'alimentacion': 'Alimentación',
            'perfil': 'Perfil',
            'logout': 'Salir'
        }
        return text_map.get(module_name, module_name.capitalize())
