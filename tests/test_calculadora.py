import pytest
from calculadora import calcular


def test_suma():
    assert calcular(5, 3, 'suma') == 8


def test_resta():
    assert calcular(10, 4, 'resta') == 6


def test_multiplicacion():
    assert calcular(3, 4, 'multiplicacion') == 12


def test_division():
    assert calcular(12, 4, 'division') == 3


def test_division_cero():
    with pytest.raises(ValueError):
        calcular(8, 0, 'division')


def test_operacion_invalida():
    with pytest.raises(ValueError):
        calcular(1, 2, 'invalida')
