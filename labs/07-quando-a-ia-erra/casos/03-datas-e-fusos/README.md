# Caso 03 · A hora do relógio não é o instante

> **Origem:** simulação didática (padrão da [política de autenticidade](../../../../docs/autenticidade.md)). A proposta abaixo foi escrita para o exercício; não há registro de que tenha vindo de uma IA.

## Problema
Um prazo termina às 23h em Brasília (UTC-3). São 01h do dia seguinte em UTC. O prazo venceu? Não: o prazo corresponde a 02h em UTC, e à 01h em UTC ainda falta 1h.

## Requisitos
Veja o [contrato](contrato.md). Este caso é sobre **fuso horário**; o caso 01 trata de fronteira entre intervalos.

## Proposta com defeito
Compila, roda e acerta quando os dois horários estão no mesmo fuso:

```python
return agora.replace(tzinfo=None) > prazo.replace(tzinfo=None)
```

Ao descartar o fuso, a comparação passa a olhar o relógio de parede. Com o prazo de 23h em UTC-3 e agora 01h em UTC do dia seguinte, a proposta responde que venceu.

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
- `datetime` sem fuso é recusado, em vez de supor o fuso local, que mudaria o resultado conforme a máquina.
- Fusos fixos com `timezone(timedelta(...))`, sem depender de banco de fusos instalado.
- `date` é recusado: um dia inteiro não é um instante.

## Limitações
Não trata horário de verão nem nomes de fuso, como `America/Sao_Paulo`. Só aceita o que já vem com deslocamento.

## Lições
- Um `datetime` sem fuso é ambíguo; o contrato precisa dizer o que fazer com ele.
- O teste precisa de dois horários em fusos diferentes para o defeito aparecer.

## Checklist de validação humana
- [ ] O contrato diz o que acontece com horário sem fuso
- [ ] Há teste com fusos diferentes
- [ ] Há teste no instante exato do prazo
