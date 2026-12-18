"""Exemplo de teste superficial: cobre o código, mas quase não valida a regra.

Este arquivo é material de estudo e não é coletado como teste. Os testes
de tests/test_cupom.py o executam para mostrar o que ele deixa passar.
"""


def verificar_superficial(aplicar_cupom):
    resultado = aplicar_cupom(10000, "PROMO10")
    assert resultado is not None
    assert isinstance(resultado, int)
    assert 0 <= resultado <= 10000
    try:
        aplicar_cupom(10000, "INVALIDO")
    except ValueError:
        pass
