"""Agenda de um auditório fictício. Horários em minutos a partir da meia-noite."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Sessao:
    inicio: int
    fim: int

    def __post_init__(self):
        if any(type(t) is not int for t in (self.inicio, self.fim)):
            raise TypeError("Use minutos inteiros.")
        if not 0 <= self.inicio < self.fim <= 1440:
            raise ValueError("Intervalo inválido para um dia.")


def conflito(a: Sessao, b: Sessao) -> bool:
    """A sessão libera a sala exatamente no minuto em que termina."""
    return max(a.inicio, b.inicio) < min(a.fim, b.fim)
