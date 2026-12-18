# Roadmap

```mermaid
flowchart LR
  F0[Fase 0: fundação] --> F1[Fase 1: LABs 07, 06, 03, 01]
  F1 --> F2[Fase 2: LABs 05, 04, 02]
  F2 --> F3[Fase 3: LABs 09, 10, 11, 12, 08]
  F3 --> F4[Fase 4: LABs 13, 14]
```

| Fase | Entrega | Dependências |
|---|---|---|
| 0 | Estrutura, modelo, políticas, CI, migração do caso existente | Python |
| 1 | Regras, testes, bugs e requisitos | Python, SQLite |
| 2 | SQL, refatoração e legado, com C# | .NET SDK, Docker, SQL Server no CI |
| 3 | Contexto, agentes, Skills, MCP e revisão | Claude Code; Go ou Codespace para o MCP |
| 4 | Estudo de caso completo e método de avaliação | evidências das fases anteriores |

A imagem oficial do SQL Server tem suporte apenas em x86-64. Resultados no SQLite não representam planos nem desempenho do SQL Server.

## Projetos públicos relacionados
- [sqlguard-mcp](https://github.com/MarcosProchnow/sqlguard-mcp): base prevista para o LAB 12.
- [curso-agentes-de-ia-com-python](https://github.com/MarcosProchnow/curso-agentes-de-ia-com-python): ideia de provedor simulado.
- [eventmaster](https://github.com/MarcosProchnow/eventmaster): referência de concorrência e arquitetura.
