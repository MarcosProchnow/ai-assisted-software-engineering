# AI-Assisted Software Engineering Lab

[Português (Brasil)](README.pt-BR.md)

How do you know whether an AI suggestion preserves a business rule? Each lab here starts with a decision, a code proposal and a test able to contradict it.

The developer stays responsible for technical decisions, business rules, security, maintainability and quality. All examples are original and fictional.

Built by Marcos Prochnow, software developer and professor. Claude Code has been part of this professional workflow since August 2026. Lab material is currently written in Portuguese.

## Start here

Python 3.10 or later. No packages, subscription or API key needed:

```sh
python3 tools/run_labs.py
```

Then reintroduce known defects and watch the tests catch them:

```sh
python3 tools/mutation.py
```

## How a lab works

```mermaid
flowchart LR
  A[Problem and contract] --> B[AI proposal]
  B --> C[Human review]
  C --> D[Automated tests]
  D --> E{Evidence holds?}
  E -- no --> B
  E -- yes --> F[Recorded decision]
```

Steps that need an AI assistant are separate from steps that run and validate code.

## Navigation

| Document | Content |
|---|---|
| [Lab index](labs/README.md) | The 14 labs and their status |
| [Execution guide](docs/guia-de-execucao.md) | Commands and requirements |
| [Skills matrix](docs/competencias.md) | What is demonstrated, with evidence |
| [Quality criteria](docs/qualidade.md) | When a lab is done |
| [Authenticity policy](docs/autenticidade.md) | Simulated versus real cases |
| [Agents and Skills](docs/agentes-e-skills.md) | Claude Code configuration |
| [Roadmap](docs/roadmap.md) | What comes next |
| [Decisions](docs/decisoes.md) | Who proposed and who decided |
| [Contributing](CONTRIBUTING.md) | How to propose a lab or a fix |

## Status

Foundation phase. One case is available: [the minute that does not exist](labs/07-quando-a-ia-erra/casos/01-minuto-de-fronteira/README.md). The other labs are planned.

[Professor Prochnow on YouTube](https://www.youtube.com/@ProfessorProchnowTI) · [MIT License](LICENSE)
