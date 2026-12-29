# SARSA

## Contrato

**Entradas e pré-condições:** Ambiente finito, alpha, gamma, epsilon, orçamento.

**Saída:** Tabela Q.

## Procedimento

```text
Inicialize Q=0.
Inicie episódio e escolha a.
Execute a, observe r,s',terminal.
Se terminal, alvo=r; senão escolha a' epsilon-greedy e alvo=r+gamma*Q(s',a').
Atualize Q(s,a).
Se não terminal, avance para s',a'; respeite limite.
```

## Exemplo resolvido

Q=2,r=-1,Q próximo escolhido=1,alpha=0,3,gamma=0,9: Q novo=1,37.

## Complexidade e limitações

O(E L |A|) tempo; on-policy, depende da política de exploração.

[Voltar ao índice](README.md)
