import threading
import unittest

from solucao.sala import Sala


def reservar_ao_mesmo_tempo(vagas, pessoas):
    """Faz `pessoas` threads reservarem juntas e força o encontro entre verificar e reservar."""
    encontro = threading.Barrier(pessoas, timeout=0.5)

    def pausa():
        try:
            encontro.wait()
        except threading.BrokenBarrierError:
            pass  # só uma thread chegou: o código serializa as reservas.

    sala = Sala(vagas, entre_verificar_e_reservar=pausa)
    largada = threading.Barrier(pessoas)
    resultados = []

    def pessoa():
        largada.wait()
        resultados.append(sala.reservar())

    threads = [threading.Thread(target=pessoa) for _ in range(pessoas)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    return sala, resultados


class TestSala(unittest.TestCase):
    def test_reservas_em_sequencia(self):
        sala = Sala(2)
        self.assertEqual([sala.reservar() for _ in range(3)], [True, True, False])
        self.assertEqual(sala.reservas, 2)

    def test_sala_sem_vagas(self):
        self.assertFalse(Sala(0).reservar())

    def test_duas_pessoas_disputam_a_ultima_vaga(self):
        sala, resultados = reservar_ao_mesmo_tempo(vagas=1, pessoas=2)
        self.assertEqual(sorted(resultados), [False, True])
        self.assertEqual(sala.reservas, 1)

    def test_nunca_passa_do_limite_com_muitas_pessoas(self):
        sala, resultados = reservar_ao_mesmo_tempo(vagas=2, pessoas=4)
        self.assertEqual(resultados.count(True), 2)
        self.assertEqual(sala.reservas, 2)

    def test_muitas_threads_sem_pausa(self):
        sala = Sala(10)
        resultados = []
        threads = [threading.Thread(target=lambda: resultados.append(sala.reservar())) for _ in range(50)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        self.assertEqual(resultados.count(True), 10)

    def test_vagas_invalidas(self):
        for invalida in [True, 1.5, "3", None]:
            with self.subTest(invalida=invalida), self.assertRaises(TypeError):
                Sala(invalida)
        with self.assertRaises(ValueError):
            Sala(-1)


if __name__ == "__main__":
    unittest.main()
