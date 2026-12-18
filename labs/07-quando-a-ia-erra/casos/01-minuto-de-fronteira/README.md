# Caso 01 · O minuto que não existe

> **Origem:** simulação didática (padrão da [política de autenticidade](../../../../docs/autenticidade.md)). Não há registro de que a proposta com `<=` tenha vindo de uma IA.

Uma palestra termina às 10h. A próxima começa às 10h. Há conflito? O auditório fica livre no minuto de término, então a resposta é **não**.

## Material

| Arquivo | Conteúdo |
|---|---|
| [contrato.md](contrato.md) | Problema, requisitos e regra de negócio |
| [roteiro-revisao.md](roteiro-revisao.md) | Checklist de validação humana |
| [revisao.md](revisao.md) | A proposta errada, a decisão e as limitações |
| [solucao/agenda.py](solucao/agenda.py) | Implementação de referência |
| [tests/test_agenda.py](tests/test_agenda.py) | Testes automatizados |
| [mutantes.json](mutantes.json) | Defeitos que os testes precisam detectar |

## Etapa com IA (opcional, exige um assistente)

1. A partir desta pasta, copie só o contrato para uma pasta vazia **fora do repositório** e abra o assistente nela. Assim ele não vê a solução.

   ```sh
   destino=$(mktemp -d) && cp contrato.md "$destino/CLAUDE.md" && echo "$destino"
   ```

2. Peça: `Implemente a regra descrita no CLAUDE.md, com testes.`
3. Antes de aceitar, aplique o roteiro de revisão. Procure um contraexemplo para a comparação com `<=`.

Esse prompt é um ponto de partida. Nenhuma resposta de IA a ele foi registrada neste repositório.

## Etapa de validação (sem IA e sem chave)

A partir desta pasta, com Python 3.10 ou superior:

```sh
python3 -m unittest discover -s tests -v
```

Um dos testes compara 6.084 pares de sessões com uma segunda implementação que enumera os minutos ocupados.

A partir da raiz, para ver os testes falharem quando um defeito é reintroduzido:

```sh
python3 tools/mutation.py
```

## Lições

- "Termina às 10h" precisa de uma definição: o minuto 600 pertence ou não à sessão?
- Testes verdes não bastam. Vale perguntar qual defeito faria cada um falhar.
