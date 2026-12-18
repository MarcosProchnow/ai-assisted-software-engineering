# Contrato do caso 02

Calcule o valor de um desconto percentual sobre o preço de um produto de uma loja fictícia.

O preço e o percentual são `Decimal`. Rejeite com `TypeError` qualquer outro tipo, inclusive `float`, `int` e booleanos, e também `NaN` e infinito. O preço não pode ser negativo nem ter mais de duas casas decimais. O percentual fica entre 0 e 100, inclusive.

O desconto é arredondado ao centavo, e a metade de um centavo sobe. Por exemplo, 5% de 2,50 são 0,125, e o desconto é 0,13.

Antes de editar, proponha cenários de teste. Use apenas a biblioteca padrão e dados sintéticos. Rode os testes que criar e indique qualquer verificação que não conseguiu executar.
