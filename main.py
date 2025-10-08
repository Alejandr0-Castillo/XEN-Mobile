"""
Aplicación Xen - Gym Tracker
Aplicación móvil para seguimiento de rutinas de ejercicio y alimentación
"""

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager

from data.database import DataManager
from screens.login_screen import LoginScreen
from screens.register_screen import RegisterScreen
from screens.main_screen import MainScreen


class XenApp(App):
    """
    Clase principal de la aplicación Xen Gym Tracker
    """
    
    def build(self):
        """
        Construye la interfaz principal de la aplicación
        
        Returns:
            ScreenManager: Gestor de pantallas de la aplicación
        """
        # Inicializar el gestor de datos
        self.data_manager = DataManager()
        
        # Configurar el gestor de pantallas
        screen_manager = ScreenManager()
        
        # Crear y agregar pantallas
        screens = [
            LoginScreen(self.data_manager, name='login'),
            RegisterScreen(self.data_manager, name='register'),
            MainScreen(self.data_manager, name='main')
        ]
        
        for screen in screens:
            screen_manager.add_widget(screen)
        
        return screen_manager


if __name__ == '__main__':
    XenApp().run()