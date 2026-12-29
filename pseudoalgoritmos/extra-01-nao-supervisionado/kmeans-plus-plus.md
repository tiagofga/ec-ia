# K-Means++

## Contrato

**Entradas e pré-condições:** X, k <= n, gerador aleatório.

**Saída:** k centros iniciais.

## Procedimento

```text
Sorteie primeiro ponto uniformemente.
Enquanto faltarem centros: calcule D² de cada ponto ao centro escolhido mais próximo; sorteie proporcionalmente a D².
Se soma zero, escolha índice ainda não selecionado uniformemente.
```

## Exemplo resolvido

0,2,8 com primeiro centro 0: probabilidades 0,4/68,64/68.

## Complexidade e limitações

O(nkd) com atualização incremental de distâncias; não garante ótimo global.

[Voltar ao índice](README.md)
