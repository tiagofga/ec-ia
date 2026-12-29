# Extra 02 - Aprendizagem por reforço

Resolva sem consulta inicialmente. Justifique respostas, mostre cálculos e registre parâmetros e resultados dos experimentos. Não há pontuação associada.

## Conceituais

**C01.** Diferencie estado, ação, recompensa, retorno e política em um robô móvel.

**C02.** Explique a propriedade de Markov e dê um exemplo de representação insuficiente.

**C03.** Compare aprendizagem supervisionada e por reforço quanto ao sinal de aprendizagem.

**C04.** Diferencie V(s) e Q(s,a) sob uma política fixa.

**C05.** Explique o princípio de Bellman e o papel do valor futuro.

**C06.** Compare efeitos de gamma=0 e gamma próximo de 1.

**C07.** Explique o papel de alpha e por que taxa constante não garante convergência geral.

**C08.** Diferencie exploração e exploitation; explique empates na política greedy.

**C09.** Compare Q-Learning off-policy e SARSA on-policy.

**C10.** Diferencie terminal natural, truncamento e avaliação sem atualização de Q.

## Cálculos e rastreamento

**R01.** Calcule retorno para recompensas -1,-1,+10 com gamma=0, 0,5 e 1.

**R02.** Um estado A permite terminar com recompensa 3 ou avançar com -1 para B, que termina com 8. Calcule V*(A) e V*(B) para gamma=0,5 e 0,9.

**R03.** Calcule atualização Q para Q=1, r=-1, máximo seguinte=4, alpha=0,5 e gamma=0,9; repita com transição terminal de recompensa 10.

**R04.** Para Q=[3,3,1,0] e epsilon=0,4, calcule probabilidades de cada ação com desempate uniforme.

**R05.** Na grade 4 × 4 da prática, trace um caminho mínimo válido e calcule retorno não descontado e descontado com gamma=0,9.

## Implementação e experimentação

**I01.** Execute q_learning_manual.py e acrescente teste para ação inválida na borda e para avaliação sem mutação de Q.

**I02.** No laboratório, acompanhe cinco transições e reconstrua alvo e atualização Q manualmente.

**I03.** Compare epsilon=0,05, 0,25 e 0,4 com três sementes, orçamento fixo e avaliação greedy separada; registre média e dispersão.

**I04.** Adapte uma cópia do código manual para SARSA e compare com Q-Learning usando mesma grade e orçamento de transições; documente a política de comportamento.

**I05.** Implemente registro de retorno descontado e não descontado por episódio e compare as curvas sem confundir os objetivos.

## Desafios avançados

**D01.** Implemente iteração de valor para o GridWorld conhecido e compare Q-Learning com a política ótima de referência para gamma=0,95.

**D02.** Introduza probabilidade de 0,2 de desvio para uma ação aleatória no ambiente; compare políticas com orçamento e sementes controlados.

**D03.** Projete experimento de sensibilidade conjunta de alpha, gamma e epsilon, com sementes de avaliação independentes, intervalos de dispersão e discussão de custo amostral.

## Autoavaliação

Confira conceitos nas notas; nos cálculos, apresente etapas e unidades; nas implementações, inclua testes e resultados reproduzíveis; nos desafios, justifique escolhas e limitações.

[Respostas numéricas para conferência](respostas.md) · [Nota visual](../../notas/extra-02-reforco/README.md) · [Laboratório](../../visualizacoes/extra-02-reforco/README.md)
