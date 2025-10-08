"""
Módulo de funciones auxiliares para la aplicación
"""

from typing import List, Dict, Any
from kivy.clock import Clock


class Helpers:
    """
    Clase con funciones auxiliares para la aplicación
    """
    
    @staticmethod
    def format_exercise_display(exercise: Dict[str, Any]) -> str:
        """
        Formatea un ejercicio para mostrar en la interfaz
        
        Args:
            exercise (Dict): Datos del ejercicio
            
        Returns:
            str: Texto formateado del ejercicio
        """
        base_text = f"{exercise['ejercicio']} - {exercise['series']}x{exercise['repeticiones']}"
        
        if exercise.get('peso', 0) > 0:
            base_text += f" ({exercise['peso']}kg)"
        
        return base_text
    
    @staticmethod
    def format_food_display(food: Dict[str, Any]) -> str:
        """
        Formatea un alimento para mostrar en la interfaz
        
        Args:
            food (Dict): Datos del alimento
            
        Returns:
            str: Texto formateado del alimento
        """
        base_text = f"{food['alimento']} - {food['cantidad']}g ({food['calorias']} cal)"
        
        if food.get('proteinas', 0) > 0:
            base_text += f" - {food['proteinas']}g prot"
        
        return base_text
    
    @staticmethod
    def calculate_total_calories(foods: List[Dict[str, Any]]) -> float:
        """
        Calcula el total de calorías de una lista de alimentos
        
        Args:
            foods (List): Lista de alimentos
            
        Returns:
            float: Total de calorías
        """
        return sum(food.get('calorias', 0) for food in foods)
    
    @staticmethod
    def calculate_bmi(weight: float, height: float) -> float:
        """
        Calcula el Índice de Masa Corporal (IMC)
        
        Args:
            weight (float): Peso en kg
            height (float): Altura en metros
            
        Returns:
            float: Valor del IMC
        """
        if height <= 0:
            return 0
        return weight / (height ** 2)
    
    @staticmethod
    def get_bmi_category(bmi: float) -> str:
        """
        Obtiene la categoría del IMC según la OMS
        
        Args:
            bmi (float): Valor del IMC
            
        Returns:
            str: Categoría del IMC
        """
        if bmi < 18.5:
            return "Bajo peso"
        elif bmi < 25:
            return "Normal"
        elif bmi < 30:
            return "Sobrepeso"
        else:
            return "Obesidad"
    
    @staticmethod
    def delayed_navigation(screen_manager, screen_name: str, delay: float = 2.0):
        """
        Navega a una pantalla después de un delay
        
        Args:
            screen_manager: Gestor de pantallas
            screen_name (str): Nombre de la pantalla destino
            delay (float): Tiempo de delay en segundos
        """
        Clock.schedule_once(lambda dt: setattr(screen_manager, 'current', screen_name), delay)