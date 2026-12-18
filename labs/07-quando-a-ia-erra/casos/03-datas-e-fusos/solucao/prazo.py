"""Prazo de entrega de uma loja fictícia."""
from datetime import datetime


def _exigir_com_fuso(valor, nome):
    if not isinstance(valor, datetime):
        raise TypeError(f"{nome} deve ser um datetime.")
    if valor.tzinfo is None or valor.utcoffset() is None:
        raise ValueError(f"{nome} precisa de fuso horário.")


def venceu(prazo: datetime, agora: datetime) -> bool:
    """O prazo venceu quando o instante atual é posterior a ele."""
    _exigir_com_fuso(prazo, "prazo")
    _exigir_com_fuso(agora, "agora")
    return agora > prazo
