# Contrato do caso 08

Aplique um cupom a um pedido de uma loja fictícia. O total é um inteiro em centavos, maior ou igual a zero. O único cupom válido é `PROMO10`, escrito exatamente assim: ele dá 10% de desconto, arredondado para baixo ao centavo, e só vale para pedidos de R$ 50,00 (5000 centavos) ou mais. Abaixo disso, o total não muda. Outro código é recusado com `ValueError`.

Rejeite com `TypeError` total que não seja `int`, inclusive booleanos, e com `ValueError` total negativo.

Antes de editar, proponha cenários de teste. Use apenas a biblioteca padrão e dados sintéticos. Rode os testes que criar e indique qualquer verificação que não conseguiu executar.
