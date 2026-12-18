# Caso 07 · Sete classes para um regex

> **Origem:** simulação didática (padrão da [política de autenticidade](../../../../docs/autenticidade.md)). O código complexo foi escrito para o exercício; não há registro de que tenha vindo de uma IA.

## Problema
Normalizar um telefone celular digitado com máscara. O contrato é curto, e uma solução correta cabe numa função.

## Requisitos
Veja o [contrato](contrato.md), que pede a solução mais simples que o cumpra.

## Proposta com defeito
[A versão complexa](inicial/telefone_complexo.py) divide o trabalho em uma classe base abstrata, cinco etapas e um encadeador. Ela cumpre o contrato. O defeito é de manutenção: para entender a regra é preciso ler a cadeia inteira, e acrescentar um caso exige decidir em que etapa ele entra.

Este caso **não** tem um defeito de comportamento. Por isso, ao contrário dos outros, o primeiro item de [mutantes.json](mutantes.json) é um defeito comum, e não a proposta.

## Como comparar
O mesmo conjunto de testes roda nas duas versões, e um teste confirma que respondem igual a todas as entradas de exemplo. Com a equivalência verificada, é seguro trocar a complexa pela simples.

Para comparar o tamanho, a partir desta pasta:

```sh
wc -l inicial/telefone_complexo.py solucao/telefone.py
```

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

## Decisões técnicas
- Manter a versão simples como solução e a complexa como material de comparação.
- Os testes do contrato são compartilhados pelas duas versões, em vez de duplicados.
- Os defeitos de [mutantes.json](mutantes.json) valem para a versão simples; a complexa é conferida pelo teste de equivalência.

## Limitações
A equivalência é verificada em um conjunto finito de entradas, não provada. Um problema maior poderia justificar mais estrutura; este não justifica.

## Lições
- Testes bons tornam a simplificação segura.
- Mais código não é mais qualidade: cada classe é mais uma coisa a manter.

## Checklist de validação humana
- [ ] Alguém consegue explicar a regra lendo só a solução
- [ ] As duas versões passam nos mesmos testes
- [ ] A estrutura extra resolve um problema que existe hoje
