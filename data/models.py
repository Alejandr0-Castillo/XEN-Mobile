"""
Modelos de datos para la aplicación Xen
Define las estructuras de datos para rutinas y alimentación
"""

from typing import TypedDict, List, Optional


class Ejercicio(TypedDict):
    """
    Modelo de datos para un ejercicio en una rutina
    """
    ejercicio: str
    series: int
    repeticiones: int
    peso: float


class Alimento(TypedDict):
    """
    Modelo de datos para un alimento registrado
    """
    alimento: str
    cantidad: float
    calorias: float
    proteinas: float


class PerfilUsuario(TypedDict):
    """
    Modelo de datos para el perfil de usuario
    """
    nombre: str
    altura: float
    peso: float
    edad: int
    objetivo: str


class Usuario(TypedDict):
    """
    Modelo de datos completo de usuario
    """
    password: str
    email: str
    profile: PerfilUsuario
    rutinas: List[Ejercicio]
    alimentacion: List[Alimento]