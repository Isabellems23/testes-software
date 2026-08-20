import pytest
from app import calcular_desconto

def test_calcular_desconto_dez_porcento() -> None:
    # Arrange é preparar
    preco = 200.0
    percentual = 10.0
    resultado_esperado = 180.0
    # Act é executar
    resultado_obtido = calcular_desconto(preco, percentual)
    # Assert é verificar
    assert resultado_obtido == resultado_esperado

