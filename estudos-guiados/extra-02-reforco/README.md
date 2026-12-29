# Estudo guiado - Aprendizagem por reforço

Resolva os cálculos antes de consultar a nota visual ou executar os programas. Material complementar, sem alteração das avaliações.

## Objetivos
Formular MDPs, calcular retornos, interpretar Bellman, atualizar Q e avaliar políticas sem treinamento durante o teste.

## Interpretação
1. Diferencie recompensa e retorno.
2. Explique a propriedade de Markov.
3. Diferencie V e Q, política e modelo.
4. Por que exploração é necessária?
5. Diferencie terminal natural e truncamento.

## Roteiro 1 - MDP
Desenhe uma grade 3 x 3 com início no canto superior esquerdo, meta no inferior direito e bloqueio central. Defina estados, ações, transições determinísticas e recompensas (-1 por passo, +10 na meta). Explique ações inválidas e condição terminal. Compare duas rotas.

## Roteiro 2 - Retorno
Para recompensas -1,-1,-1,+10, calcule retorno com gamma=0, 0,5, 0,9 e 1. Calcule também o retorno a partir do segundo passo. Explique a diferença entre desconto e soma usada nos relatórios.

## Roteiro 3 - Bellman
Considere estado A com ação sair (recompensa 4, terminal) ou avançar (recompensa -1, estado B); em B a única ação termina com recompensa 8. Com gamma=0,9, calcule V*(B), Q*(A,sair), Q*(A,avançar) e V*(A). Repita para gamma=0,5.

## Roteiro 4 - Q-Learning
Inicialize Q(A,avançar)=0 e Q(B,sair)=0. Com alpha=0,5 e gamma=0,9, execute duas trajetórias A→B→terminal, com recompensas -1 e 8. Registre alvo, erro temporal e novo Q a cada passo. Compare com atualização terminal incorreta que inclui bootstrap.

## Roteiro 5 - Exploração
Para quatro ações com Q=[2,2,0,-1] e epsilon=0,2, calcule probabilidades de seleção quando empates greedy são uniformes. Repita com epsilon=0 e 1. Compare o alvo de SARSA com Q-Learning se a próxima ação escolhida tem Q=0 e o máximo é 2.

## Roteiro 6 - Prática
Execute q_learning.py conforme README. Compare três sementes predefinidas, diferentes alpha, gamma e epsilon e orçamento fixo de episódios. Registre retorno médio, taxa de sucesso, passos e política aprendida. Compare com política aleatória em episódios separados, sem atualizar Q. Discuta variabilidade, limites de passos e ausência de garantia de convergência em treino finito.

## Entrega sugerida
Rastreamento de Q, tabela de experimentos, curva de aprendizagem e discussão de limitações.

## Autoavaliação
- [ ] Formulo MDP e calculo retornos.
- [ ] Aplico Bellman e atualização Q.
- [ ] Distingo SARSA e Q-Learning.
- [ ] Avalio sem modificar a política.

[Nota visual](../../notas/extra-02-reforco/README.md) · [Exemplos Python](https://github.com/tiagofga/ec-ia/tree/main/exemplos/extra-02-reforco)

[Laboratório interativo](../../visualizacoes/extra-02-reforco/README.md)

[Exercícios de fixação](../../exercicios/extra-02-reforco/README.md)
