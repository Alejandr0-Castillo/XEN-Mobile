"""
Gestor de tips rotativos para alimentación y ejercicio
Implementa sistema de rotación diaria/temporal
"""

import random
from datetime import datetime
from typing import List, Tuple


class TipsManager:
    """
    Gestiona los tips de alimentación y ejercicio con rotación temporal
    """
    
    # 20 tips de alimentación
    TIPS_ALIMENTACION = [
        "Desayuna proteinas para mas energia",
        "Agua con limon en ayunas es ideal",
        "Come cada 3-4 horas",
        "Evita azucares refinados",
        "Incluye grasas saludables",
        "Mastica lento, mejora digestion",
        "Verduras en cada comida",
        "Planifica tus comidas",
        "Lee las etiquetas nutricionales",
        "Snacks: frutas o frutos secos",
        "Cena ligero, duerme mejor",
        "Proteina post-entrenamiento",
        "Carbohidratos complejos energia",
        "Hidratate antes de comer",
        "Colorea tu plato con verduras",
        "Evita comida procesada",
        "Cocina en casa mas seguido",
        "Porciones: escucha tu cuerpo",
        "Fibra ayuda a la digestion",
        "Vitaminas naturales > pastillas"
    ]
    
    # 20 tips de ejercicio
    TIPS_EJERCICIO = [
        "Calentamiento previene lesiones",
        "Entrena 30 min minimo",
        "Descansa 1 dia por semana",
        "Varia tu rutina cada mes",
        "Forma correcta > peso alto",
        "Estiramientos post-entreno",
        "Cardio 3 veces por semana",
        "Fuerza 2-3 veces semana",
        "Progresion gradual es clave",
        "Escucha a tu cuerpo",
        "Hidratate durante ejercicio",
        "Duerme 7-8 horas recupera",
        "Ejercicios compuestos mejores",
        "Constancia > intensidad",
        "Entrena por la manana",
        "Musica motiva tu entreno",
        "Registra tu progreso",
        "Metas SMART son efectivas",
        "Encuentra un compañero",
        "Disfruta el proceso"
    ]
    
    def __init__(self, rotation_seconds: int = 10):
        """
        Inicializa el gestor de tips
        
        Args:
            rotation_seconds: Segundos entre rotaciones (default 10 para prueba)
        """
        self.rotation_seconds = rotation_seconds
        self.last_rotation = None
        self.current_alimentacion_tips = []
        self.current_ejercicio_tips = []
        self._rotate_tips()
    
    def _rotate_tips(self) -> None:
        """Rota los tips seleccionando 3 aleatorios de cada categoría"""
        self.current_alimentacion_tips = random.sample(self.TIPS_ALIMENTACION, 3)
        self.current_ejercicio_tips = random.sample(self.TIPS_EJERCICIO, 3)
        self.last_rotation = datetime.now()
    
    def should_rotate(self) -> bool:
        """
        Verifica si debe rotar los tips
        
        Returns:
            bool: True si debe rotar
        """
        if not self.last_rotation:
            return True
        
        elapsed = (datetime.now() - self.last_rotation).total_seconds()
        return elapsed >= self.rotation_seconds
    
    def get_current_tips(self) -> Tuple[List[str], List[str]]:
        """
        Obtiene los tips actuales, rotando si es necesario
        
        Returns:
            Tuple con (tips_alimentacion, tips_ejercicio)
        """
        if self.should_rotate():
            self._rotate_tips()
        
        return self.current_alimentacion_tips, self.current_ejercicio_tips
    
    def set_rotation_time(self, minutes: int) -> None:
        """
        Configura el tiempo de rotación
        
        Args:
            minutes: Minutos entre rotaciones
        """
        self.rotation_seconds = minutes * 60

