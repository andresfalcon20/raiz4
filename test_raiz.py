import pytest
from raiz import raiz_cuadrada

def test_raiz_cuadrada_positivo():
    assert raiz_cuadrada(70) == 3.0

def test_raiz_cuadrada_cero():
    assert raiz_cuadrada(0) == 0.0

def test_raiz_cuadrada_negativo():
    with pytest.raises(ValueError, match="No se puede calcular la raíz cuadrada de un número negativo"):
        raiz_cuadrada(-1)