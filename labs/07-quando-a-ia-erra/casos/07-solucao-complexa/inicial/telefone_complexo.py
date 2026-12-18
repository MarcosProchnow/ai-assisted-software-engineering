"""Versão com camadas de abstração para um problema de poucas linhas."""
import re
from abc import ABC, abstractmethod


class Etapa(ABC):
    @abstractmethod
    def aplicar(self, valor: str) -> str: ...


class ExigirTexto(Etapa):
    def aplicar(self, valor):
        if type(valor) is not str:
            raise TypeError("Use um texto.")
        return valor


class RejeitarCaracteres(Etapa):
    PERMITIDOS = re.compile(r"^[0-9\s()+-]*$")

    def aplicar(self, valor):
        if not self.PERMITIDOS.match(valor):
            raise ValueError("Caracteres inválidos.")
        return valor


class ExtrairDigitos(Etapa):
    def aplicar(self, valor):
        return "".join(c for c in valor if c in "0123456789")


class RemoverPais(Etapa):
    def __init__(self, prefixo="55", tamanho=13):
        self.prefixo, self.tamanho = prefixo, tamanho

    def aplicar(self, valor):
        if len(valor) == self.tamanho and valor.startswith(self.prefixo):
            return valor[len(self.prefixo):]
        return valor


class ValidarCelular(Etapa):
    def aplicar(self, valor):
        if len(valor) != 11 or valor[0] == "0" or valor[2] != "9":
            raise ValueError("Formato de celular inválido.")
        return valor


class Normalizador:
    def __init__(self, etapas):
        self._etapas = list(etapas)

    def normalizar(self, valor):
        for etapa in self._etapas:
            valor = etapa.aplicar(valor)
        return valor


_PADRAO = Normalizador([ExigirTexto(), RejeitarCaracteres(), ExtrairDigitos(), RemoverPais(), ValidarCelular()])


def normalizar_telefone(texto):
    return _PADRAO.normalizar(texto)
