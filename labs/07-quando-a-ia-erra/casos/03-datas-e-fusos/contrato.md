# Contrato do caso 03

Decida se o prazo de uma entrega fictícia venceu.

O prazo e o instante atual são `datetime` **com fuso horário**. Rejeite com `ValueError` um `datetime` sem fuso, e com `TypeError` qualquer outro tipo, inclusive `date`. O prazo venceu quando o instante atual é **posterior** ao prazo; no instante exato, ainda não venceu. A comparação vale para instantes, não para a hora marcada no relógio: 23h em UTC-3 é o mesmo instante que 02h do dia seguinte em UTC.

Antes de editar, proponha cenários de teste. Use apenas a biblioteca padrão e dados sintéticos. Rode os testes que criar e indique qualquer verificação que não conseguiu executar.
