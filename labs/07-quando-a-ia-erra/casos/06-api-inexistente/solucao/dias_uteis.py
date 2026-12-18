"""Dias úteis de uma loja fictícia (segunda a sexta, sem feriados)."""
from datetime import date, timedelta


def proximo_dia_util(data: date) -> date:
    """O dia útil seguinte à data: sexta, sábado e domingo levam à segunda."""
    if type(data) is not date:
        raise TypeError("Use datetime.date.")
    dias = {4: 3, 5: 2}.get(data.weekday(), 1)
    return data + timedelta(days=dias)
