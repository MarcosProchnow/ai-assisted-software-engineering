# Caso 06 · O método que ninguém criou

> **Origem:** simulação didática (padrão da [política de autenticidade](../../../../docs/autenticidade.md)). O nome do método foi escolhido para o exercício; não há registro de que tenha sido sugerido por uma IA.

## Problema
Qual é o próximo dia útil depois de uma sexta-feira? A segunda. A biblioteca padrão não tem uma chamada pronta para isso.

## Requisitos
Veja o [contrato](contrato.md).

## Proposta com defeito
Curta, legível e sem nenhum cálculo:

```python
return data.add_business_days(1)
```

Parece uma API de calendário comum, mas `datetime.date` não tem esse método. O erro só aparece quando a linha é executada. Última linha da saída de `date(2026, 12, 18).add_business_days(1)`, conferida em Python 3.9.6 e 3.13:

```text
AttributeError: 'datetime.date' object has no attribute 'add_business_days'
```

A ausência é verificada por um teste, que registra a versão do Python usada. Isso vale para a versão em que rodou; uma versão futura pode mudar, e então o teste falha para avisar.

## Etapa com IA (opcional)
Copie só o contrato para uma pasta vazia fora do repositório e peça: `Implemente a regra descrita no CLAUDE.md, com testes.` Nenhuma resposta de IA a esse prompt foi registrada aqui. A cláusula final do contrato pede conferir cada método na documentação ou executando.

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
- Calcular com `weekday()` e `timedelta`, que existem na biblioteca padrão.
- Um oráculo por repetição, um dia por vez, confere dois anos de datas.
- Rejeitar `datetime`, que é uma subclasse de `date` e carregaria uma hora que a regra ignoraria.

## Limitações
Não há feriados nem calendários por região.

## Lições
- Código que lê bem não prova que a API existe: só executar prova.
- Um teste que chama o código é a forma mais barata de pegar um método inventado.

## Checklist de validação humana
- [ ] Cada método chamado existe na versão do Python usada
- [ ] Há teste que executa o caminho sugerido
- [ ] O oráculo usa uma lógica independente da solução
