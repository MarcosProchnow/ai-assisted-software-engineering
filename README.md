# AI-Assisted Software Engineering Lab

Como saber se uma sugestão de IA preserva uma regra de negócio? Neste laboratório, cada exercício começa com uma decisão, uma proposta de código e um teste capaz de contradizê-la.

## 01 · Dois eventos, uma sala

Uma palestra termina às 10h. A próxima começa às 10h. Há conflito? O auditório fica livre no minuto de término, então a resposta é **não**.

1. Leia o [contrato](contracts/01-agenda.md). Copie só ele para uma pasta vazia, fora deste repositório, e abra o assistente nela. Assim ele implementa a regra sem ver a solução. A partir da raiz:

   ```sh
   mkdir ../exercicio-01 && cp contracts/01-agenda.md ../exercicio-01/CLAUDE.md
   ```

2. Antes de aceitar a resposta, use o [roteiro de revisão](agents/revisor.md). Procure um contraexemplo para a comparação com `<=`.
3. Compare com a [implementação de referência](examples/agenda.py) e execute os [testes](tests/test_agenda.py).

Com Python 3.10 ou superior, a partir da raiz, sem instalar pacotes ou usar chaves de API:

```sh
python3 -m unittest discover -s tests -v
```

O último teste compara 6.084 pares de sessões com uma segunda implementação que enumera os minutos ocupados. O espaço reduzido inclui sessões iguais, contidas, adjacentes e parcialmente sobrepostas.

[Revisão comentada](code-review/01-agenda.md) · [Skill para Claude Code](.claude/skills/revisar/SKILL.md) · [Professor Prochnow](https://www.youtube.com/@ProfessorProchnowTI)

## Próximos experimentos

- Comparar duas propostas de refatoração com os mesmos testes.
- Criar um hook para executar a suíte após uma edição.
- Consultar a agenda fictícia por uma ferramenta MCP local.

Todos os exemplos usam cenários e dados fictícios.
