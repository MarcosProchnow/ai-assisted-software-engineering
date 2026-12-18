# Caso 04 · O zero que sumiu

> **Origem:** simulação didática (padrão da [política de autenticidade](../../../../docs/autenticidade.md)). A proposta abaixo foi escrita para o exercício; não há registro de que tenha vindo de uma IA.

## Problema
Um aluno tirou 0 em uma prova e 10 em outra, e uma terceira nota ainda não foi lançada. Qual é a média? 5,0: o zero é uma nota; a ausência não é.

## Requisitos
Veja o [contrato](contrato.md).

## Proposta com defeito
Curta, idiomática e correta para listas sem zero:

```python
if not nota:
    continue
```

`not nota` é verdadeiro para `None`, mas também para `0`. A proposta trata "sem nota" e "nota zero" como a mesma coisa: `media([0, 10])` devolve 10,0 em vez de 5,0.

## Etapa com IA (opcional)
Copie só o contrato para uma pasta vazia fora do repositório e peça: `Implemente a regra descrita no CLAUDE.md, com testes.` Nenhuma resposta de IA a esse prompt foi registrada aqui.

## Validação (sem IA e sem chave)
A partir desta pasta:

```sh
python3 -m unittest discover -s tests -v
```

A partir da raiz:

```sh
python3 tools/mutation.py
```

O primeiro defeito de [mutantes.json](mutantes.json) é exatamente a proposta acima.

## Decisões técnicas
- Comparar com `None` explicitamente (`is None`), em vez de testar o valor como booleano.
- Lista sem notas lançadas devolve `None`, e não 0, para não confundir "sem dados" com "média zero".
- Booleanos são recusados, porque `True` é um `int` em Python.

## Limitações
Não há ponderação de notas nem arredondamento da média.

## Lições
- "Vazio" e "zero" são valores diferentes, e o contrato precisa dizer qual é qual.
- Um teste só com notas positivas deixa a proposta passar.

## Checklist de validação humana
- [ ] O contrato define o que significa `None`
- [ ] Há teste com zero e com ausência na mesma lista
- [ ] Há teste de lista sem nenhuma nota lançada
