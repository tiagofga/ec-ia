# Agrupamento hierárquico aglomerativo

## Contrato

**Entradas e pré-condições:** X, ligação single/complete/average.

**Saída:** Sequência de fusões.

## Procedimento

```text
Inicialize grupos unitários.
Enquanto houver mais de um grupo, encontre par com menor distância de ligação, registre altura, funda o par e atualize distâncias.
Corte a hierarquia no nível desejado.
```

## Exemplo resolvido

0,2,8,10: single linkage funde pares a 2 e depois a 6.

## Complexidade e limitações

Implementação ingênua O(n³) tempo e O(n²) espaço com matriz; sensível à ligação.

[Voltar ao índice](README.md)
