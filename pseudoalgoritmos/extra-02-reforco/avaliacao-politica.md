# Avaliação de política

## Contrato

**Entradas e pré-condições:** Política congelada, ambiente, sementes, E episódios, limite L.

**Saída:** Retorno médio, sucesso e passos.

## Procedimento

```text
Para cada episódio reinicie ambiente, execute política sem atualizar Q, acumule recompensas e passos até terminal ou limite.
Registre sucesso conforme meta; reporte médias e dispersão.
```

## Exemplo resolvido

Retornos 5,3,-30: média -22/3; dois sucessos em três se os primeiros atingiram a meta.

## Complexidade e limitações

O(E L |A|) para política greedy tabular; estimativas dependem da amostragem.

[Voltar ao índice](README.md)
