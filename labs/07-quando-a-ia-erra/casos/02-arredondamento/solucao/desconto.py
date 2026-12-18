"""Desconto percentual de uma loja fictícia."""
from decimal import Decimal, ROUND_HALF_UP

CENTAVO = Decimal("0.01")


def _exigir_decimal(valor, nome):
    if type(valor) is not Decimal or not valor.is_finite():
        raise TypeError(f"{nome} deve ser um Decimal finito.")


def desconto(preco: Decimal, percentual: Decimal) -> Decimal:
    """Valor do desconto, arredondado ao centavo, com a metade subindo."""
    _exigir_decimal(preco, "preco")
    _exigir_decimal(percentual, "percentual")
    if preco < 0 or preco != preco.quantize(CENTAVO):
        raise ValueError("O preço não pode ser negativo nem ter mais de duas casas.")
    if not 0 <= percentual <= 100:
        raise ValueError("O percentual fica entre 0 e 100.")
    return (preco * percentual / 100).quantize(CENTAVO, rounding=ROUND_HALF_UP)
