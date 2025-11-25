Debemos instalar pytest para ejecutar pruebas:
pip install pytest

para ejecutar las pruebas de manera global posteriormente a la descarga de pytest
ejecutar el siguiente comando:
python -m pytest tests/ -v

Y para las pruebas unitarias:

Solo pruebas de login
python -m pytest tests/test_login.py -v

Solo pruebas de registro
python -m pytest tests/test_register.py -v

Solo pruebas de rutinas
python -m pytest tests/test_rutinas.py -v

Solo pruebas de alimentación
python -m pytest tests/test_alimentacion.py -v

Solo pruebas de perfil
python -m pytest tests/test_perfil.py -v