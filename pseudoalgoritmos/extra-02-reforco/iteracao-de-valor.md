# Iteração de valor

## Contrato

**Entradas e pré-condições:** MDP finito conhecido, gamma < 1, tolerância positiva, limite T.

**Saída:** Valores e política greedy.

## Procedimento

```text
Inicialize V=0.
A cada iteração, para cada estado não terminal calcule máximo sobre ações da esperança de r+gamma*V(s') usando valores anteriores e zero futuro em terminais.
Pare por tolerância ou T.
Extraia política greedy.
```

## Exemplo resolvido

A pode terminar com 4 ou ir a B com -1; B termina com 8. gamma=0,9: V*(A)=6,2.

## Complexidade e limitações

O(T|S|²|A|) para transições densas; exige modelo.

[Voltar ao índice](README.md)
