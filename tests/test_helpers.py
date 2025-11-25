"""
Pruebas para las funciones auxiliares
"""
import pytest
from utils.helpers import Helpers


class TestHelpers:
    """Pruebas de las funciones auxiliares"""
    
    def test_format_exercise_display(self):
        """Prueba formateo de ejercicio para display"""
        exercise = {
            'ejercicio': 'Press banca',
            'series': 3,
            'repeticiones': 10,
            'peso': 60.0
        }
        
        result = Helpers.format_exercise_display(exercise)
        expected = "Press banca - 3x10 (60.0kg)"
        assert result == expected
        
    def test_format_exercise_display_no_weight(self):
        """Prueba formateo de ejercicio sin peso"""
        exercise = {
            'ejercicio': 'Flexiones',
            'series': 3,
            'repeticiones': 15,
            'peso': 0
        }
        
        result = Helpers.format_exercise_display(exercise)
        expected = "Flexiones - 3x15"
        assert result == expected
        
    def test_format_food_display(self):
        """Prueba formateo de alimento para display"""
        food = {
            'alimento': 'Pechuga de pollo',
            'cantidad': 200.0,
            'calorias': 330.0,
            'proteinas': 62.0
        }
        
        result = Helpers.format_food_display(food)
        expected = "Pechuga de pollo - 200.0g (330.0 cal) - 62.0g prot"
        assert result == expected
        
    def test_format_food_display_no_protein(self):
        """Prueba formateo de alimento sin proteínas"""
        food = {
            'alimento': 'Manzana',
            'cantidad': 150.0,
            'calorias': 80.0,
            'proteinas': 0
        }
        
        result = Helpers.format_food_display(food)
        expected = "Manzana - 150.0g (80.0 cal)"
        assert result == expected
        
    def test_calculate_total_calories(self):
        """Prueba cálculo de calorías totales"""
        foods = [
            {'alimento': 'Pollo', 'calorias': 330.0},
            {'alimento': 'Arroz', 'calorias': 200.0},
            {'alimento': 'Ensalada', 'calorias': 50.0}
        ]
        
        total = Helpers.calculate_total_calories(foods)
        assert total == 580.0
        
    def test_calculate_bmi(self):
        """Prueba cálculo de IMC"""
        # Peso: 70kg, Altura: 1.75m
        bmi = Helpers.calculate_bmi(70, 1.75)
        expected = 70 / (1.75 ** 2)  # 22.857
        assert abs(bmi - expected) < 0.001
        
    def test_get_bmi_category(self):
        """Prueba categorización de IMC"""
        assert Helpers.get_bmi_category(17.0) == "Bajo peso"
        assert Helpers.get_bmi_category(22.0) == "Normal"
        assert Helpers.get_bmi_category(27.0) == "Sobrepeso"
        assert Helpers.get_bmi_category(32.0) == "Obesidad"