# Caso 05 · A última vaga, duas vezes

> **Origem:** simulação didática (padrão da [política de autenticidade](../../../../docs/autenticidade.md)). A proposta abaixo foi escrita para o exercício; não há registro de que tenha vindo de uma IA.

## Problema
Resta uma vaga e duas pessoas reservam no mesmo instante. Só uma pode ficar com ela.

## Requisitos
Veja o [contrato](contrato.md).

## Proposta com defeito
Funciona em qualquer teste sequencial:

```python
def reservar(self):
    if self._vagas - self._reservas <= 0:
        return False
    self._reservas += 1
    return True
```

Entre a verificação e o incremento, outra thread pode fazer a mesma verificação. As duas veem uma vaga livre e as duas reservam.

No [mutantes.json](mutantes.json) o primeiro defeito troca a trava por uma que não exclui ninguém. O efeito é equivalente ao da proposta acima, mas o código mutado não é idêntico a ela.

## Como o teste fica determinístico
Corridas dependem de sorte, e um teste que falha às vezes não serve de evidência. Aqui o construtor aceita uma pausa entre verificar e reservar. O teste faz as threads se encontrarem ali com uma barreira: sem a trava, as duas passam da verificação antes de qualquer reserva; com a trava, só uma chega e a barreira expira após 0,5 s.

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
- Uma trava envolve a verificação e a reserva, de modo que as duas ações viram uma só.
- A pausa injetada existe só para teste e não altera o comportamento quando ausente.

## Limitações
O teste demonstra esta corrida, não prova a ausência de outras. A trava vale para threads de um processo; vários processos ou servidores pedem uma restrição no banco de dados. O teste de 50 threads sem pausa não é confiável para detectar o defeito: depende de como as threads são escalonadas.

## Lições
- Verificar e agir são duas operações; a corrida mora entre elas.
- Teste de concorrência precisa de um ponto de controle, não de sorte.

## Checklist de validação humana
- [ ] A verificação e a reserva estão sob a mesma trava
- [ ] O teste força o encontro das threads
- [ ] O teste foi repetido várias vezes sem variar o resultado
