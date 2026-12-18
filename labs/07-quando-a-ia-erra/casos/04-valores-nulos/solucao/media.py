"""Média de notas de um aluno fictício."""


def media(notas):
    """Média das notas lançadas, ou None se não houver nenhuma."""
    lancadas = []
    for nota in notas:
        if nota is None:
            continue
        if type(nota) is not int:
            raise TypeError("A nota deve ser um inteiro ou None.")
        if not 0 <= nota <= 100:
            raise ValueError("A nota fica entre 0 e 100.")
        lancadas.append(nota)
    if not lancadas:
        return None
    return sum(lancadas) / len(lancadas)
