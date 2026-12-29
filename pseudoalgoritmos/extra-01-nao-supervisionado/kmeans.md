# K-Means

## Contrato

**Entradas e pré-condições:** X, k entre 1 e n, centros iniciais, limite T.

**Saída:** Atribuições, centros e inércia.

## Procedimento

```text
Repita até estabilidade ou T: atribua cada ponto ao centro mais próximo, resolvendo empates pelo índice; recalcule médias dos grupos não vazios; mantenha centro anterior para grupo vazio.
Recalcule atribuições e inércia ao terminar.
```

## Exemplo resolvido

0,2,8,10 com centros 0,8 produz médias 1,9 e inércia 4.

## Complexidade e limitações

O(Tnkd); mínimo local, grupos vazios e sensibilidade à escala.

[Voltar ao índice](README.md)
