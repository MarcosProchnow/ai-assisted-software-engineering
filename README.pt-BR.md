# Laboratório de Engenharia de Software Assistida por IA

[English](README.md)

Como saber se uma sugestão de IA preserva uma regra de negócio? Cada laboratório começa com uma decisão, uma proposta de código e um teste capaz de contradizê-la.

Quem desenvolve continua responsável pelas decisões técnicas, pelas regras de negócio, pela segurança, pela manutenção e pela qualidade. Todos os exemplos são originais e fictícios.

Criado por Marcos Prochnow, desenvolvedor de software e professor, que usa o Claude Code no fluxo profissional desde agosto de 2026.

## Comece aqui

Python 3.10 ou superior. Sem instalar pacotes, sem assinatura e sem chave de API:

```sh
python3 tools/run_labs.py
```

Depois, reintroduza defeitos conhecidos e veja os testes detectá-los:

```sh
python3 tools/mutation.py
```

## Como funciona um laboratório

```mermaid
flowchart LR
  A[Problema e contrato] --> B[Proposta da IA]
  B --> C[Revisão humana]
  C --> D[Testes automatizados]
  D --> E{A evidência se sustenta?}
  E -- não --> B
  E -- sim --> F[Decisão registrada]
```

As etapas que exigem um assistente de IA ficam separadas das que executam e validam o código.

## Navegação

| Documento | Conteúdo |
|---|---|
| [Índice dos laboratórios](labs/README.md) | Os 14 labs e o estado de cada um |
| [Guia de execução](docs/guia-de-execucao.md) | Comandos e requisitos |
| [Matriz de competências](docs/competencias.md) | O que está demonstrado, com evidência |
| [Critérios de qualidade](docs/qualidade.md) | Quando um lab está pronto |
| [Política de autenticidade](docs/autenticidade.md) | Casos simulados e reais |
| [Agentes e Skills](docs/agentes-e-skills.md) | Configuração do Claude Code |
| [Roadmap](docs/roadmap.md) | O que vem a seguir |
| [Decisões](docs/decisoes.md) | Quem propôs e quem decidiu |
| [Contribuição](CONTRIBUTING.md) | Como propor um lab ou uma correção |

## Estado

Fase de fundação. Há um caso disponível: [o minuto que não existe](labs/07-quando-a-ia-erra/casos/01-minuto-de-fronteira/README.md). Os demais laboratórios estão planejados.

[Professor Prochnow no YouTube](https://www.youtube.com/@ProfessorProchnowTI) · [Licença MIT](LICENSE)
