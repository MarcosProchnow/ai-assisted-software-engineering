# LAB 07 · Quando a IA erra

Respostas plausíveis, que rodam e parecem certas, e a evidência que as contradiz.

Cada caso declara sua origem, conforme a [política de autenticidade](../../docs/autenticidade.md). **Todos os casos atuais são simulações didáticas:** os defeitos foram escritos para o exercício, e nenhum é apresentado como erro de uma IA.

Em cada caso, o primeiro item de `mutantes.json` é a proposta com defeito (no caso 05, uma substituição de efeito equivalente: a trava vira uma que não exclui ninguém), e `python3 tools/mutation.py` confirma que os testes a detectam. O caso 07 é a exceção: o defeito dele é de manutenção, e a equivalência das duas versões é conferida por teste.

| Caso | Tema | Origem | Estado |
|---|---|---|---|
| [01 · O minuto que não existe](casos/01-minuto-de-fronteira/README.md) | Código que roda, com regra de negócio incorreta (comparação de fronteira) | simulação didática | disponível |
| [02 · A metade que vai para o par](casos/02-arredondamento/README.md) | Erro de arredondamento | simulação didática | disponível |
| [03 · A hora do relógio não é o instante](casos/03-datas-e-fusos/README.md) | Comparação incorreta de datas e horários | simulação didática | disponível |
| [04 · O zero que sumiu](casos/04-valores-nulos/README.md) | Tratamento inadequado de valores nulos | simulação didática | disponível |
| [05 · A última vaga, duas vezes](casos/05-concorrencia/README.md) | Problema de concorrência | simulação didática | disponível |
| [06 · O método que ninguém criou](casos/06-api-inexistente/README.md) | API inexistente | simulação didática | disponível |
| [07 · Sete classes para um regex](casos/07-solucao-complexa/README.md) | Solução excessivamente complexa | simulação didática | disponível |
| [08 · O teste que passa sem provar nada](casos/08-teste-superficial/README.md) | Teste que passa sem validar o requisito | simulação didática | disponível |

## Casos reais
Nenhum ainda. Um caso só entra como "ocorrido real" com a confirmação da pessoa responsável e o link para o commit ou PR.
