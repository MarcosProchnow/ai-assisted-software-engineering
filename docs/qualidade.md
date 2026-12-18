# Critérios de qualidade

Um laboratório está pronto quando:

1. roda do zero, sem chave de API, pelos comandos do README;
2. os testes passam no CI;
3. os testes falham quando o defeito é reintroduzido;
4. a origem de cada caso está declarada;
5. cada número tem o comando que o produz;
6. respostas de IA gravadas têm data, modelo e versão da ferramenta;
7. as decisões registram quem propôs e quem decidiu;
8. não há dados pessoais, caminhos locais nem credenciais.

## Indicadores verificáveis

| Indicador | Como obter |
|---|---|
| Testes dos laboratórios | `python3 tools/run_labs.py` |
| Testes das ferramentas | `python3 -m unittest discover -s tools/tests` |
| Defeitos detectados | `python3 tools/mutation.py` |
| Links quebrados | `python3 tools/check_links.py` |

Os valores atuais aparecem na execução do CI de cada commit. Cobertura de linhas ainda não é medida.

Os defeitos de `mutantes.json` são escolhidos à mão. Detectar todos não significa que os testes cubram qualquer defeito possível.
