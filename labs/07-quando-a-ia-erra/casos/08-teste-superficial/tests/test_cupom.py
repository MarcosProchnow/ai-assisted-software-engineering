import io
import unittest

from proposta_teste_superficial import verificar_superficial
from solucao.cupom import aplicar_cupom


def cupom_ignora_o_minimo(total, codigo):
    """Defeito de exemplo: esquece o pedido mínimo."""
    if codigo != "PROMO10":
        raise ValueError("Cupom inválido.")
    return total - total * 10 // 100


class ContratoCupom:
    aplicar = None

    def test_desconto_de_dez_por_cento(self):
        self.assertEqual(self.aplicar(10000, "PROMO10"), 9000)

    def test_minimo_exato_recebe_desconto(self):
        self.assertEqual(self.aplicar(5000, "PROMO10"), 4500)

    def test_abaixo_do_minimo_nao_muda(self):
        for total in [0, 1, 4999]:
            with self.subTest(total=total):
                self.assertEqual(self.aplicar(total, "PROMO10"), total)

    def test_arredonda_o_desconto_para_baixo(self):
        self.assertEqual(self.aplicar(5005, "PROMO10"), 4505)
        self.assertEqual(self.aplicar(5009, "PROMO10"), 4509)
        self.assertEqual(self.aplicar(9999, "PROMO10"), 9000)

    def test_codigo_invalido(self):
        for codigo in ["OUTRO", "promo10", "PROMO10 ", ""]:
            with self.subTest(codigo=codigo), self.assertRaises(ValueError):
                self.aplicar(10000, codigo)

    def test_total_invalido(self):
        for total in [True, 10.5, "100", None]:
            with self.subTest(total=total), self.assertRaises(TypeError):
                self.aplicar(total, "PROMO10")
        with self.assertRaises(ValueError):
            self.aplicar(-1, "PROMO10")


class TestSolucao(ContratoCupom, unittest.TestCase):
    aplicar = staticmethod(aplicar_cupom)


class TestTesteSuperficial(unittest.TestCase):
    def test_o_teste_superficial_aprova_a_solucao(self):
        verificar_superficial(aplicar_cupom)

    def test_o_teste_superficial_tambem_aprova_o_defeito(self):
        verificar_superficial(cupom_ignora_o_minimo)

    def test_os_testes_do_contrato_reprovam_o_defeito(self):
        suite_do_defeito = type("Defeito", (ContratoCupom, unittest.TestCase),
                                {"aplicar": staticmethod(cupom_ignora_o_minimo)})
        resultado = unittest.TextTestRunner(stream=io.StringIO()).run(
            unittest.defaultTestLoader.loadTestsFromTestCase(suite_do_defeito))
        self.assertFalse(resultado.wasSuccessful())


if __name__ == "__main__":
    unittest.main()
