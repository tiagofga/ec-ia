# Retorno descontado

## Contrato

**Entradas e pré-condições:** Recompensas de episódio finito, gamma entre 0 e 1.

**Saída:** Retornos por instante.

## Procedimento

```text
Inicialize G=0.
Percorra recompensas em ordem inversa: G=r+gamma*G; armazene G no instante correspondente.
```

## Exemplo resolvido

-1,-1,10 com gamma=0,9: retorno inicial 6,2.

## Complexidade e limitações

O(T) tempo e espaço para todos os retornos.

[Voltar ao índice](README.md)
