"""Reservas de uma sala fictícia com vagas limitadas."""
import threading


class Sala:
    def __init__(self, vagas, entre_verificar_e_reservar=None):
        if type(vagas) is not int:
            raise TypeError("As vagas devem ser um inteiro.")
        if vagas < 0:
            raise ValueError("As vagas não podem ser negativas.")
        self._vagas = vagas
        self._reservas = 0
        self._trava = threading.Lock()
        self._pausa = entre_verificar_e_reservar or (lambda: None)

    @property
    def reservas(self):
        return self._reservas

    def reservar(self):
        with self._trava:
            if self._vagas - self._reservas <= 0:
                return False
            self._pausa()
            self._reservas += 1
            return True
