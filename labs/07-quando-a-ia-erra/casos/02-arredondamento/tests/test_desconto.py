import unittest
from decimal import Decimal as D

from solucao.desconto import desconto


class TestDesconto(unittest.TestCase):
    def test_a_metade_de_um_centavo_sobe(self):
        self.assertEqual(desconto(D("2.50"), D("5")), D("0.13"))
        self.assertEqual(desconto(D("0.50"), D("5")), D("0.03"))
        self.assertEqual(desconto(D("1.50"), D("5")), D("0.08"))

    def test_menos_que_a_metade_desce(self):
        self.assertEqual(desconto(D("2.49"), D("5")), D("0.12"))

    def test_mais_que_a_metade_sobe(self):
        self.assertEqual(desconto(D("2.51"), D("5")), D("0.13"))

    def test_resultado_exato(self):
        self.assertEqual(str(desconto(D("100.00"), D("10"))), "10.00")

    def test_extremos(self):
        self.assertEqual(desconto(D("19.99"), D("0")), D("0.00"))
        self.assertEqual(desconto(D("19.99"), D("100")), D("19.99"))
        self.assertEqual(desconto(D("0.00"), D("50")), D("0.00"))

    def test_valores_invalidos(self):
        casos = [(D("-0.01"), D("5")), (D("1.005"), D("5")), (D("10"), D("-1")), (D("10"), D("100.01"))]
        for preco, percentual in casos:
            with self.subTest(preco=preco, percentual=percentual), self.assertRaises(ValueError):
                desconto(preco, percentual)

    def test_tipos_invalidos(self):
        for invalido in [1.5, 10, True, "10", D("NaN"), D("Infinity")]:
            for argumentos in [(invalido, D("5")), (D("10.00"), invalido)]:
                with self.subTest(argumentos=argumentos), self.assertRaises(TypeError):
                    desconto(*argumentos)

    def test_oraculo_com_inteiros(self):
        # Segunda implementação, só com inteiros: a metade sobe com (x + 50) // 100.
        for centavos in range(0, 301):
            for percentual in range(0, 101):
                esperado = D((centavos * percentual + 50) // 100).scaleb(-2)
                obtido = desconto(D(centavos).scaleb(-2), D(percentual))
                self.assertEqual(obtido, esperado, (centavos, percentual))


if __name__ == "__main__":
    unittest.main()
