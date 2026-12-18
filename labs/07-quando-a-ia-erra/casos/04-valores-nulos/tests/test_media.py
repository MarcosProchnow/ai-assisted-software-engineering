import unittest

from solucao.media import media


class TestMedia(unittest.TestCase):
    def test_zero_e_uma_nota(self):
        self.assertEqual(media([0, 10]), 5.0)
        self.assertEqual(media([0]), 0.0)
        self.assertEqual(media([0, 0]), 0.0)

    def test_none_nao_entra_na_media(self):
        self.assertEqual(media([None, 8, None, 10]), 9.0)

    def test_sem_notas_lancadas(self):
        self.assertIsNone(media([]))
        self.assertIsNone(media([None]))
        self.assertIsNone(media([None, None]))

    def test_extremos(self):
        self.assertEqual(media([100, 100]), 100.0)
        self.assertEqual(media([0, 100]), 50.0)

    def test_resultado_fracionario(self):
        self.assertAlmostEqual(media([7, 8, 8]), 23 / 3)

    def test_tipos_invalidos(self):
        for invalido in [True, False, 7.5, "7"]:
            with self.subTest(invalido=invalido), self.assertRaises(TypeError):
                media([5, invalido])

    def test_notas_fora_do_intervalo(self):
        for invalida in [-1, 101]:
            with self.subTest(invalida=invalida), self.assertRaises(ValueError):
                media([5, invalida])

    def test_nao_altera_a_lista(self):
        notas = [None, 0, 7]
        media(notas)
        self.assertEqual(notas, [None, 0, 7])


if __name__ == "__main__":
    unittest.main()
