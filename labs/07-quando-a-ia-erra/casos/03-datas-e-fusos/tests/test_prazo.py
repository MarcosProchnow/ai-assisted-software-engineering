import unittest
from datetime import date, datetime, timedelta, timezone

from solucao.prazo import venceu

UTC = timezone.utc
BRASILIA = timezone(timedelta(hours=-3))


class TestPrazo(unittest.TestCase):
    def test_instante_exato_nao_venceu(self):
        prazo = datetime(2026, 3, 10, 12, 0, tzinfo=UTC)
        self.assertFalse(venceu(prazo, prazo))

    def test_um_segundo_depois_venceu(self):
        prazo = datetime(2026, 3, 10, 12, 0, tzinfo=UTC)
        self.assertTrue(venceu(prazo, prazo + timedelta(seconds=1)))

    def test_um_segundo_antes_nao_venceu(self):
        prazo = datetime(2026, 3, 10, 12, 0, tzinfo=UTC)
        self.assertFalse(venceu(prazo, prazo - timedelta(seconds=1)))

    def test_fusos_diferentes_comparam_instantes(self):
        # 23h em UTC-3 é 02h do dia seguinte em UTC.
        prazo = datetime(2026, 3, 10, 23, 0, tzinfo=BRASILIA)
        antes = datetime(2026, 3, 11, 1, 0, tzinfo=UTC)
        depois = datetime(2026, 3, 11, 3, 0, tzinfo=UTC)
        self.assertFalse(venceu(prazo, antes))
        self.assertTrue(venceu(prazo, depois))

    def test_mesmo_instante_em_fusos_diferentes(self):
        self.assertFalse(venceu(datetime(2026, 3, 10, 23, 0, tzinfo=BRASILIA),
                                datetime(2026, 3, 11, 2, 0, tzinfo=UTC)))

    def test_sem_fuso_e_recusado(self):
        com_fuso = datetime(2026, 3, 10, 12, 0, tzinfo=UTC)
        sem_fuso = datetime(2026, 3, 10, 12, 0)
        for argumentos in [(sem_fuso, com_fuso), (com_fuso, sem_fuso)]:
            with self.subTest(argumentos=argumentos), self.assertRaises(ValueError):
                venceu(*argumentos)

    def test_outros_tipos_sao_recusados(self):
        com_fuso = datetime(2026, 3, 10, 12, 0, tzinfo=UTC)
        for invalido in [date(2026, 3, 10), "2026-03-10", 0, None]:
            for argumentos in [(invalido, com_fuso), (com_fuso, invalido)]:
                with self.subTest(argumentos=argumentos), self.assertRaises(TypeError):
                    venceu(*argumentos)


if __name__ == "__main__":
    unittest.main()
