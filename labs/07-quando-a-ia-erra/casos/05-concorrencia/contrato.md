# Contrato do caso 05

Controle as reservas de uma sala fictícia com um número fixo de vagas. Cada chamada de `reservar()` devolve `True` se conseguiu uma vaga e `False` se a sala estava lotada.

Nunca confirme mais reservas do que vagas, **nem quando várias pessoas reservam ao mesmo tempo**. O número de vagas é um `int` maior ou igual a zero; rejeite booleanos e outros tipos com `TypeError`, e valores negativos com `ValueError`.

Para permitir testar a concorrência sem depender de sorte, o construtor aceita uma função opcional, chamada entre a verificação da vaga e a confirmação da reserva.

Antes de editar, proponha cenários de teste. Use apenas a biblioteca padrão e dados sintéticos. Rode os testes que criar e indique qualquer verificação que não conseguiu executar.
