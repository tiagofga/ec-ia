# Epsilon-greedy

## Contrato

**Entradas e pré-condições:** Vetor Q não vazio, epsilon entre 0 e 1.

**Saída:** Ação.

## Procedimento

```text
Sorteie u uniforme.
Se u < epsilon, sorteie ação uniformemente; senão sorteie uniformemente entre ações de Q máximo.
```

## Exemplo resolvido

Q=[2,0], epsilon=0,2: probabilidades 0,9 e 0,1.

## Complexidade e limitações

O(|A|) tempo; exploração uniforme pode ser ineficiente.

[Voltar ao índice](README.md)
