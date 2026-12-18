import sys
import unittest
from datetime import date, datetime, timedelta

from solucao.dias_uteis import proximo_dia_util


class TestDiasUteis(unittest.TestCase):
    def test_semana_conhecida(self):
        # 14/12/2026 é uma segunda-feira.
        esperado = {
            date(2026, 12, 14): date(2026, 12, 15),
            date(2026, 12, 17): date(2026, 12, 18),
            date(2026, 12, 18): date(2026, 12, 21),  # sexta
            date(2026, 12, 19): date(2026, 12, 21),  # sábado
            date(2026, 12, 20): date(2026, 12, 21),  # domingo
        }
        for data, proximo in esperado.items():
            with self.subTest(data=data):
                self.assertEqual(proximo_dia_util(data), proximo)

    def test_virada_de_ano(self):
        self.assertEqual(proximo_dia_util(date(2027, 12, 31)), date(2028, 1, 3))

    def test_oraculo_por_repeticao(self):
        # Segunda implementação: avança um dia por vez até cair de segunda a sexta.
        data = date(2026, 1, 1)
        while data < date(2028, 1, 1):
            esperado = data + timedelta(days=1)
            while esperado.weekday() >= 5:
                esperado += timedelta(days=1)
            self.assertEqual(proximo_dia_util(data), esperado, data)
            data += timedelta(days=1)

    def test_tipos_invalidos(self):
        for invalido in [datetime(2026, 12, 17, 10, 0), "2026-12-17", 20261217, None]:
            with self.subTest(invalido=invalido), self.assertRaises(TypeError):
                proximo_dia_util(invalido)

    def test_a_api_sugerida_nao_existe_nesta_versao_do_python(self):
        # Evidência executada: o método usado na proposta não existe em datetime.date.
        # Se um dia passar a existir, este teste falha e o caso deve ser revisto.
        self.assertFalse(hasattr(date, "add_business_days"), sys.version)


if __name__ == "__main__":
    unittest.main()
