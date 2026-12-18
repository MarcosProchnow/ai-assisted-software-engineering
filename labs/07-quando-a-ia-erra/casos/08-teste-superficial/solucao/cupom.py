"""Cupom de desconto de uma loja fictícia."""

CODIGO = "PROMO10"
MINIMO = 5000


def aplicar_cupom(total: int, codigo: str) -> int:
    if type(total) is not int:
        raise TypeError("O total deve ser um inteiro em centavos.")
    if total < 0:
        raise ValueError("O total não pode ser negativo.")
    if codigo != CODIGO:
        raise ValueError("Cupom inválido.")
    if total < MINIMO:
        return total
    return total - total * 10 // 100
