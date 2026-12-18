# Caso 08 · O teste que passa sem provar nada

> **Origem:** simulação didática (padrão da [política de autenticidade](../../../../docs/autenticidade.md)). Os testes superficiais e o defeito foram escritos para o exercício; não há registro de que tenham vindo de uma IA.

## Problema
Um cupom dá 10% de desconto, mas só em pedidos de R$ 50,00 ou mais. Um conjunto de testes que "cobre" o código pode ficar verde mesmo que a regra do mínimo não exista.

## Requisitos
Veja o [contrato](contrato.md).

## Proposta com defeito
O [teste superficial](proposta_teste_superficial.py) chama a função, confere que o resultado existe, é um `int` e está entre 0 e o total. Todas essas verificações passam para a solução correta **e** para uma versão que esquece o pedido mínimo:

```python
return total - total * 10 // 100   # sem o if do mínimo
```

O que falta é verificar o valor: 10000 deve virar 9000, 4999 não pode mudar, 5000 está no limite.

## O que os testes executam
Em [tests/test_cupom.py](tests/test_cupom.py):

| Teste | Afirma |
|---|---|
| `test_o_teste_superficial_aprova_a_solucao` | o teste superficial passa na solução |
| `test_o_teste_superficial_tambem_aprova_o_defeito` | e passa no defeito: não serve para detectá-lo |
| `test_os_testes_do_contrato_reprovam_o_defeito` | os testes do contrato falham no defeito |

O primeiro item de [mutantes.json](mutantes.json) é o mesmo defeito, e o `tools/mutation.py` confirma que os testes do contrato o detectam.

## Etapa com IA (opcional)
Copie só o contrato para uma pasta vazia fora do repositório e peça: `Implemente a regra descrita no CLAUDE.md, com testes.` Nenhuma resposta de IA a esse prompt foi registrada aqui. Depois, aplique a pergunta deste caso a cada teste: qual defeito o faria falhar?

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
- O teste superficial fica fora de `tests/`, como material de estudo; o que o ensina é o teste que o executa contra o defeito.
- Os testes do contrato são um mixin, aplicado à solução e ao defeito.

## Limitações
Há um defeito de exemplo e um teste superficial de exemplo; isso mostra o mecanismo, não mede a qualidade de testes em geral. Cobertura de linhas não é medida neste caso.

## Lições
- Teste verde só importa se existe um defeito que o deixaria vermelho.
- Verificar o valor exato, o limite e a recusa é o que torna o teste útil.

## Checklist de validação humana
- [ ] Cada teste afirma um valor ou um erro específico
- [ ] Há teste no limite exato e logo abaixo dele
- [ ] Reintroduzir o defeito faz algum teste falhar
