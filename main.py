"""
Aplicación Xen - Gym Tracker
Aplicación móvil para seguimiento de rutinas de ejercicio y alimentación
Desarrollada con Python y Kivy siguiendo patrones de diseño profesionales
"""

from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, FadeTransition
from kivy.core.window import Window
from kivy.core.text import LabelBase
from kivy.config import Config

from data.database import DataManager
from screens.login_screen import LoginScreen
from screens.register_screen import RegisterScreen
from screens.main_screen import MainScreen
from utils.theme import AppConfig

# Configuración de ventana para móvil antes de iniciar la app
Config.set('graphics', 'width', str(AppConfig.WINDOW_WIDTH))
Config.set('graphics', 'height', str(AppConfig.WINDOW_HEIGHT))
Config.set('graphics', 'resizable', '0')  # No redimensionable para simular móvil
Config.write()

# Configurar el tamaño de ventana (para desarrollo en desktop)
Window.size = (AppConfig.WINDOW_WIDTH, AppConfig.WINDOW_HEIGHT)

# Registrar fuente personalizada (similar a GG Sans)
# Usamos Segoe UI en Windows que es similar a GG Sans
LabelBase.register(
    name='GGSans',
    fn_regular='C:/Windows/Fonts/segoeui.ttf',
    fn_bold='C:/Windows/Fonts/segoeuib.ttf'
)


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
        # Configurar el título de la ventana
        self.title = 'Xen - Gym Tracker'
        
        # Inicializar el gestor de datos
        self.data_manager = DataManager()
        
        # Configurar el gestor de pantallas con transición suave
        screen_manager = ScreenManager(transition=FadeTransition(duration=0.3))
        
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