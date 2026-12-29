# BSAS

## Contrato

**Entradas e pré-condições:** X ordenado, limiar L >= 0, máximo q >= 1.

**Saída:** Grupos e médias.

## Procedimento

```text
Para cada x: se não há grupos, crie um; senão encontre média mais próxima.
Se distância > L e há capacidade, crie grupo; caso contrário atribua ao mais próximo e atualize sua média incrementalmente.
```

## Exemplo resolvido

0,2,8 com L=3 e q=2 gera {0,2} e {8}.

## Complexidade e limitações

O(nqd) tempo; O(qd+n) espaço com atribuições. Depende da ordem.

[Voltar ao índice](README.md)
