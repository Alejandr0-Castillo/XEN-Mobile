"""
Script para descargar y registrar las fuentes de Ionicons en Kivy
"""

import os
import sys
import requests
from pathlib import Path
from kivy.core.text import LabelBase

# Ruta para almacenar las fuentes
FONTS_DIR = Path("assets/fonts")
FONTS_DIR.mkdir(parents=True, exist_ok=True)

# URLs de las fuentes Ionicons (Sharp)
IONICONS_FONT_URL = "https://github.com/ionic-team/ionicons/raw/v7.3.0/dist/fonts/ionicons.ttf"


def download_ionicons_font():
    """Descarga la fuente de Ionicons si no existe"""
    font_path = FONTS_DIR / "ionicons.ttf"
    
    if font_path.exists():
        print(f"Fuente Ionicons ya existe: {font_path}")
        return str(font_path)
    
    try:
        print("Descargando fuente Ionicons...")
        response = requests.get(IONICONS_FONT_URL, timeout=30)
        response.raise_for_status()
        
        with open(font_path, 'wb') as f:
            f.write(response.content)
        
        print(f"Fuente Ionicons descargada: {font_path}")
        return str(font_path)
    except Exception as e:
        print(f"Error descargando fuente Ionicons: {e}")
        return None


def register_ionicons_font():
    """Registra la fuente de Ionicons en Kivy"""
    font_path = download_ionicons_font()
    
    if font_path and os.path.exists(font_path):
        try:
            LabelBase.register(
                name='Ionicons',
                fn_regular=font_path
            )
            print("Fuente Ionicons registrada en Kivy")
            return True
        except Exception as e:
            print(f"Error registrando fuente Ionicons: {e}")
            return False
    return False


# Mapeo de nombres de iconos a códigos Unicode de Ionicons
# Estos códigos son aproximaciones - necesitamos los códigos reales de Ionicons
IONICONS_CODES = {
    'home-sharp': '\uf448',  # Aproximado
    'trophy-sharp': '\uf4b1',  # Aproximado
    'restaurant-sharp': '\uf4f4',  # Aproximado
    'person-circle-sharp': '\uf520',  # Aproximado
    'return-down-back-sharp': '\uf4fc',  # Aproximado
    'paper-plane-sharp': '\uf51d',  # Aproximado
    'person-sharp': '\uf51f',  # Aproximado
    'lock-closed-sharp': '\uf50a',  # Aproximado
    'mail-sharp': '\uf50f',  # Aproximado
}

if __name__ == '__main__':
    register_ionicons_font()


