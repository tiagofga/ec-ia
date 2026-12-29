# Silhouette

## Contrato

**Entradas e pré-condições:** X e partição com 2 a n-1 grupos.

**Saída:** Coeficientes individuais e média.

## Procedimento

```text
Para cada ponto não unitário, calcule a média a das distâncias aos demais do próprio grupo e b como menor média a outro grupo.
Retorne (b-a)/max(a,b), ou zero se denominador zero.
Para unitários retorne zero.
Calcule média.
```

## Exemplo resolvido

0 em {0,2}, {8,10}: a=2,b=9,s=7/9.

## Complexidade e limitações

O(n²d) tempo por cálculo direto; favorece grupos compactos.

[Voltar ao índice](README.md)
