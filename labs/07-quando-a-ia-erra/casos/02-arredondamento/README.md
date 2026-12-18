# Caso 02 · A metade que vai para o par

> **Origem:** simulação didática (padrão da [política de autenticidade](../../../../docs/autenticidade.md)). A proposta abaixo foi escrita para o exercício; não há registro de que tenha vindo de uma IA.

## Problema
Um desconto de 5% sobre R$ 2,50 vale R$ 0,125. Qual é o desconto em centavos? A regra da loja fictícia é: a metade sobe, então R$ 0,13.

## Requisitos
Veja o [contrato](contrato.md).

## Proposta com defeito
Código que roda, devolve um `Decimal` com duas casas e parece correto:

```python
return round(preco * percentual / 100, 2)
```

O `round` do Python arredonda a metade **para o par**, e não para cima:

| Entrada | Esperado | Proposta |
|---|---|---|
| 2,50 a 5% | 0,13 | 0,12 |
| 1,50 a 5% | 0,08 | 0,08 (coincide) |

Quem testa só com valores que não caem na metade, ou só com os que coincidem, não vê o defeito.

## Etapa com IA (opcional)
Copie só o contrato para uma pasta vazia fora do repositório e peça: `Implemente a regra descrita no CLAUDE.md, com testes.` Nenhuma resposta de IA a esse prompt foi registrada aqui.

## Validação (sem IA e sem chave)
A partir desta pasta:

```sh
python3 -m unittest discover -s tests -v
```

A partir da raiz, para confirmar que a proposta acima, o truncamento e outros defeitos são detectados:

```sh
python3 tools/mutation.py
```

O primeiro defeito de [mutantes.json](mutantes.json) é exatamente a proposta acima.

## Decisões técnicas
- `Decimal` para dinheiro, com a regra de arredondamento escrita no contrato.
- Tipos estritos: `float` e `int` são recusados para não deixar um valor impreciso entrar sem aviso.
- Um oráculo com inteiros (`(x + 50) // 100`) cobre 30.401 combinações de preço e percentual.

## Limitações
Moeda única, sem imposto nem arredondamento de totais com vários itens.

## Lições
- A regra de arredondamento é requisito de negócio e precisa estar no contrato.
- Um teste de arredondamento precisa de entradas que caem exatamente na metade.

## Checklist de validação humana
- [ ] A regra de arredondamento do contrato é a que o negócio quer
- [ ] Os testes incluem valores na metade exata
- [ ] Os defeitos de `mutantes.json` são detectados
