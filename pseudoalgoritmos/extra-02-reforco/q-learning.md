# Q-Learning

## Contrato

**Entradas e pré-condições:** Ambiente finito, alpha, gamma, epsilon, episódios e limite de passos.

**Saída:** Tabela Q.

## Procedimento

```text
Inicialize Q=0.
Em cada episódio reinicie estado.
Escolha ação epsilon-greedy, observe r,s',terminal.
Alvo=r se terminal, senão r+gamma*max Q(s',b).
Atualize Q(s,a) += alpha*(alvo-Q(s,a)).
Avance estado; pare em terminal ou limite.
```

## Exemplo resolvido

Q=2,r=-1,max=5,alpha=0,3,gamma=0,9: Q novo=2,45.

## Complexidade e limitações

O(E L |A|) tempo, O(|S||A|) espaço; treino finito não garante ótimo.

[Voltar ao índice](README.md)
