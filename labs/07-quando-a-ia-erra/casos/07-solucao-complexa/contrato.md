# Contrato do caso 07

Normalize um telefone celular brasileiro fictício digitado por uma pessoa. A entrada é um texto que pode ter espaços, parênteses, hífens e sinal de mais. O resultado são os 11 dígitos: dois do DDD (o primeiro de 1 a 9), o dígito 9 e mais oito.

O prefixo de país `55` é opcional e é removido quando o número tem 13 dígitos. Dígito significa 0 a 9: algarismos de outros alfabetos não valem. Qualquer caractere que não seja dígito, espaço, parêntese, hífen ou sinal de mais torna a entrada inválida (`ValueError`), assim como qualquer número fora desse formato. Rejeite com `TypeError` o que não for texto.

Prefira a solução mais simples que cumpra o contrato.

Antes de editar, proponha cenários de teste. Use apenas a biblioteca padrão e dados sintéticos. Rode os testes que criar e indique qualquer verificação que não conseguiu executar.
