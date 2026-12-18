"""Normalização de telefone celular fictício."""
import re


def normalizar_telefone(texto: str) -> str:
    if type(texto) is not str:
        raise TypeError("Use um texto.")
    if re.search(r"[^0-9\s()+-]", texto):
        raise ValueError("Caracteres inválidos.")
    digitos = re.sub(r"[^0-9]", "", texto)
    if len(digitos) == 13 and digitos.startswith("55"):
        digitos = digitos[2:]
    if not re.fullmatch(r"[1-9][0-9]9[0-9]{8}", digitos):
        raise ValueError("Formato de celular inválido.")
    return digitos
