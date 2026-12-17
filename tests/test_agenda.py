import unittest
from examples.agenda import Sessao, conflito


class TestAgenda(unittest.TestCase):
    def test_fronteiras(self):
        self.assertFalse(conflito(Sessao(540, 600), Sessao(600, 660)))

    def test_sobreposicao_de_um_minuto(self):
        self.assertTrue(conflito(Sessao(540, 601), Sessao(600, 660)))

    def test_dia_inteiro(self):
        self.assertTrue(conflito(Sessao(0, 1440), Sessao(1439, 1440)))

    def test_invalidos(self):
        for dados in [(-1, 20), (60, 60), (120, 100), (0, 1441)]:
            with self.subTest(dados=dados), self.assertRaises(ValueError):
                Sessao(*dados)

    def test_tipos(self):
        for inicio in [True, "0", 0.5]:
            with self.assertRaises(TypeError):
                Sessao(inicio, 60)

    def test_oraculo(self):
        # Uma implementação independente enumera os minutos ocupados.
        casos = [Sessao(i, j) for i in range(12) for j in range(i + 1, 13)]
        for a in casos:
            for b in casos:
                comum = set(range(a.inicio, a.fim)).intersection(range(b.inicio, b.fim))
                self.assertEqual(conflito(a, b), bool(comum), (a, b))
