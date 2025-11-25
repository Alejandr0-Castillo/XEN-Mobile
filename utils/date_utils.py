"""
Utilidades para manejo de fechas en la aplicación Xen
Formatea fechas y agrupa por días (hoy, ayer, nombre del día)
"""

from datetime import datetime, timedelta
from typing import Dict, List, Any


def get_today_date() -> str:
    """
    Obtiene la fecha de hoy en formato YYYY-MM-DD
    
    Returns:
        str: Fecha en formato YYYY-MM-DD
    """
    return datetime.now().strftime('%Y-%m-%d')


def format_date_display(date_str: str) -> str:
    """
    Formatea una fecha para mostrar al usuario (hoy, ayer, o nombre del día)
    
    Args:
        date_str: Fecha en formato YYYY-MM-DD
        
    Returns:
        str: Texto formateado (hoy, ayer, o nombre del día en español)
    """
    try:
        date_obj = datetime.strptime(date_str, '%Y-%m-%d')
        today = datetime.now().date()
        date_date = date_obj.date()
        
        # Comparar solo la fecha, sin hora
        if date_date == today:
            return 'Hoy'
        elif date_date == today - timedelta(days=1):
            return 'Ayer'
        else:
            # Días de la semana en español
            dias_semana = ['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
            return dias_semana[date_obj.weekday()]
    except (ValueError, AttributeError):
        return date_str


def group_by_date(items: List[Dict[str, Any]], date_key: str = 'fecha') -> Dict[str, List[Dict[str, Any]]]:
    """
    Agrupa una lista de items por fecha
    
    Args:
        items: Lista de diccionarios con datos
        date_key: Clave que contiene la fecha en cada item
        
    Returns:
        Dict: Diccionario agrupado por fecha (clave: texto de fecha, valor: lista de items)
    """
    grouped = {}
    
    for item in items:
        # Si no tiene fecha, usar fecha de hoy
        fecha = item.get(date_key, get_today_date())
        fecha_display = format_date_display(fecha)
        
        if fecha_display not in grouped:
            grouped[fecha_display] = []
        
        grouped[fecha_display].append(item)
    
    # Ordenar por fecha (más reciente primero)
    # Hoy -> Ayer -> Días de la semana
    orden_dias = ['Hoy', 'Ayer', 'Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']
    sorted_groups = {}
    
    # Primero agregar en orden conocido
    for dia in orden_dias:
        if dia in grouped:
            sorted_groups[dia] = grouped[dia]
    
    # Luego agregar cualquier otro día no reconocido
    for dia, items_list in grouped.items():
        if dia not in sorted_groups:
            sorted_groups[dia] = items_list
    
    return sorted_groups
