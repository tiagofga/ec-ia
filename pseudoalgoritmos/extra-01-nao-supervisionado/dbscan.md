# DBSCAN

## Contrato

**Entradas e pré-condições:** X, eps >= 0, min_samples >= 1.

**Saída:** Grupos e ruído.

## Procedimento

```text
Marque todos não visitados.
Para cada ponto não visitado, visite e obtenha vizinhos incluindo o próprio.
Se insuficientes, marque ruído provisório.
Senão crie grupo e expanda fila de vizinhos: visite novos pontos, acrescente vizinhos dos núcleos e atribua pontos ainda sem grupo, inclusive ruído provisório.
```

## Exemplo resolvido

0,2,8,10,20 com eps=2 e min_samples=2 gera dois grupos e ruído 20.

## Complexidade e limitações

O(n²d) com busca exaustiva; densidades variáveis e bordas ambíguas.

[Voltar ao índice](README.md)
