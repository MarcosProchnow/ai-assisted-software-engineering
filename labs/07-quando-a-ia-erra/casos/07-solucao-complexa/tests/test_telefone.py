import unittest

from inicial.telefone_complexo import normalizar_telefone as complexa
from solucao.telefone import normalizar_telefone as simples

VALIDOS = {
    "(11) 91234-5678": "11912345678",
    "11912345678": "11912345678",
    "+55 11 91234-5678": "11912345678",
    "5511912345678": "11912345678",
    " 11 9 1234 5678 ": "11912345678",
    "55 91234-5678": "55912345678",  # DDD 55, sem prefixo de país
    "91 99999-0000": "91999990000",
}
INVALIDOS = [
    "", "abc", "(11) 9123a4-5678", "11 91234-567", "11 912345-6789", "01 91234-5678",
    "11 81234-5678", "(11) 1234-5678", "99 55 91234-5678", "11 91234-5678 ramal 2",
    "11 9\uff11234-5678", "11 91234-5678\u0661",  # algarismos fora de 0 a 9
]
TIPOS_INVALIDOS = [None, 11912345678, 1.5, b"11912345678", ["11912345678"]]


class ContratoTelefone:
    normalizar = None

    def test_numeros_validos(self):
        for entrada, esperado in VALIDOS.items():
            with self.subTest(entrada=entrada):
                self.assertEqual(self.normalizar(entrada), esperado)

    def test_numeros_invalidos(self):
        for entrada in INVALIDOS:
            with self.subTest(entrada=entrada), self.assertRaises(ValueError):
                self.normalizar(entrada)

    def test_tipos_invalidos(self):
        for entrada in TIPOS_INVALIDOS:
            with self.subTest(entrada=entrada), self.assertRaises(TypeError):
                self.normalizar(entrada)


class TestSimples(ContratoTelefone, unittest.TestCase):
    normalizar = staticmethod(simples)


class TestComplexa(ContratoTelefone, unittest.TestCase):
    normalizar = staticmethod(complexa)


class TestEquivalencia(unittest.TestCase):
    def test_as_duas_versoes_respondem_igual(self):
        entradas = list(VALIDOS) + INVALIDOS + ["+55 (11) 9 1234-5678", "5599912345678", "+", "()"]
        for entrada in entradas:
            with self.subTest(entrada=entrada):
                self.assertEqual(self.resultado(simples, entrada), self.resultado(complexa, entrada))

    @staticmethod
    def resultado(funcao, entrada):
        try:
            return ("ok", funcao(entrada))
        except Exception as erro:
            return ("erro", type(erro))


if __name__ == "__main__":
    unittest.main()
