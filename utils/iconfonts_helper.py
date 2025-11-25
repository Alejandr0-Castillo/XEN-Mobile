"""
Helper para obtener texto en lugar de iconos
"""


def get_icon_text(icon_name: str) -> str:
    """
    Obtiene el texto correspondiente al icono
    
    Args:
        icon_name: Nombre del icono
        
    Returns:
        str: Texto correspondiente
    """
    # Mapeo de nombres de iconos a texto
    icon_map = {
        'home-sharp': '',  # Inicio (el texto ya está en el botón)
        'trophy-sharp': 'RU',  # Rutina
        'restaurant-sharp': 'ALI',  # Alimentación
        'person-circle-sharp': '',  # Perfil (el texto ya está en el botón)
        'return-down-back-sharp': 'MENU',  # Menú lateral
        'paper-plane-sharp': 'Ingresar',  # Login
        'person-sharp': '',  # Sin icono
        'lock-closed-sharp': '',  # Sin icono
        'mail-sharp': '',  # Sin icono
        'email': '',  # Sin icono
        'user': '',  # Sin icono
        'lock': '',  # Sin icono
        'password': '',  # Sin icono
    }
    
    return icon_map.get(icon_name, '')  # Retorna texto o cadena vacía
