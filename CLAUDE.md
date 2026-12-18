# Regras do laboratório

Laboratório público e didático de engenharia de software assistida por IA.

## Antes de mudar
- Leia o README do laboratório e o `contrato.md` do caso.
- Preserve os testes existentes.

## Conteúdo
- Todos os exemplos são originais e fictícios. Nunca use código, dados ou regras de empresas, dados pessoais reais ou credenciais.
- Siga `docs/autenticidade.md`: um caso é "simulação didática" até a pessoa responsável confirmar que ocorreu de verdade.
- Não invente métricas. Todo número vem com o comando que o produz.
- Não preencha "Decidido por" sem aprovação explícita.

## Verificação
Rode a partir da raiz e informe o que não conseguiu executar:

- `python3 tools/run_labs.py`
- `python3 -m unittest discover -s tools/tests`
- `python3 tools/mutation.py`
- `python3 tools/check_links.py`

Não faça push sem autorização.
