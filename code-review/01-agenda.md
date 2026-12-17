# Revisão 01 · O minuto que não existe

Proposta para avaliar em aula:

```python
return a.inicio <= b.fim and b.inicio <= a.fim
```

Com A = [540, 600) e B = [600, 660), as duas condições são verdadeiras. Mas A ocupa os minutos 540 a 599 e B começa no 600. A proposta bloqueia uma reserva válida.

**Decisão** · Usar a comparação estrita entre o início mais tardio e o fim mais cedo. A interseção precisa ter duração positiva. O teste de fronteira evita a regressão. O teste com um minuto em comum impede que a correção aceite sobreposições curtas.

Este é um exemplo didático de revisão. O contrato não cobre eventos que atravessam a meia-noite.
