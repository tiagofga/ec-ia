# Nota visual Extra 02 - Aprendizagem por reforço

**Questão central:** como um agente aprende decisões sequenciais a partir das consequências de suas ações?

## Objetivos e pré-requisitos

Retomar agentes inteligentes, estados, ações e busca (Aulas 02 a 04). Ao final, formular um MDP, calcular retornos descontados, interpretar Bellman, atualizar uma Q-Table e distinguir treinamento de avaliação.

```mermaid
flowchart LR
 A["Agente"] -->|Ação| B["Ambiente"]
 B -->|Novo estado e recompensa| A
 A --> C["Atualizar estimativa de valor"]
 C --> D["Melhorar decisões"]
 D --> A
```

## MDP e retorno

Um processo de decisão de Markov é descrito por estados S, ações A, probabilidades de transição P, recompensas R e fator de desconto gamma. A propriedade de Markov exige que a distribuição do próximo estado e recompensa dependa do estado atual e ação, não de todo o histórico. Uma representação incompleta pode violar essa hipótese.

A política pi(a|s) é a probabilidade de escolher a ação a no estado s. O objetivo é maximizar o retorno esperado, não necessariamente a recompensa imediata.

```text
G_t = r_(t+1) + gamma*r_(t+2) + gamma²*r_(t+3) + ...
```

Com recompensas -1, -1, +10 e gamma=0,9, o retorno é -1-0,9+8,1=6,2. O retorno não descontado é 8. Com gamma=0, apenas a recompensa imediata importa. Em tarefas continuadas, gamma inferior a 1 ajuda a manter retornos limitados sob recompensas limitadas.

## Funções de valor e Bellman

V_pi(s) é o retorno esperado seguindo pi a partir de s. Q_pi(s,a) é o retorno esperado ao executar a e depois seguir pi. A equação de Bellman decompõe o retorno em recompensa imediata e valor futuro:

```text
V_pi(s) = Σ_a pi(a|s) Σ_(s',r) P(s',r|s,a) [r + gamma V_pi(s')]
Q*(s,a) = Σ_(s',r) P(s',r|s,a) [r + gamma max_b Q*(s',b)]
```

Em transições terminais, a contribuição futura é zero. Programação dinâmica utiliza o modelo de transições; Q-Learning aprende a partir de amostras, sem precisar conhecer P.

## Q-Learning tabular

```text
alvo = r + gamma max_b Q(s',b)   # se não terminal
alvo = r                        # se terminal
delta = alvo - Q(s,a)
Q(s,a) = Q(s,a) + alpha*delta
```

alpha controla o tamanho da atualização. gamma controla o peso do futuro. epsilon controla a exploração na política epsilon-greedy: com probabilidade epsilon escolhe-se uma ação aleatória, caso contrário uma ação de maior Q. A ação aleatória pode coincidir com a greedy.

### Exemplo resolvido

Q(s,a)=2, recompensa=-1, maior Q no próximo estado=5, alpha=0,3 e gamma=0,9. O alvo é -1+4,5=3,5. O erro temporal é 1,5 e o novo Q é 2+0,45=2,45. Se a transição fosse terminal com recompensa 10, o alvo seria 10 e o novo Q seria 4,4. Não se deve somar valor futuro ao terminal.

```mermaid
flowchart TD
 A["Inicializar Q"] --> B["Iniciar episódio"]
 B --> C["Escolher ação epsilon-greedy"]
 C --> D["Observar recompensa e estado seguinte"]
 D --> E["Calcular alvo e atualizar Q"]
 E --> F{"Terminal ou limite?"}
 F -->|Não| C
 F -->|Sim| G{"Mais episódios?"}
 G -->|Sim| B
 G -->|Não| H["Avaliar política sem atualizar Q"]
```

Q-Learning é off-policy: o alvo usa a melhor ação estimada, ainda que o comportamento explore. SARSA, como extensão comparativa, usa a próxima ação efetivamente escolhida no alvo. A tabela ocupa O(|S||A|) posições; cada atualização com busca do máximo custa O(|A|). Em espaços grandes ou contínuos, a representação tabular torna-se inadequada.

## GridWorld da prática

O script q_learning.py usa a seguinte grade determinística, com quatro ações cardeais:

| | Coluna 0 | Coluna 1 | Coluna 2 | Coluna 3 |
|---|---|---|---|---|
| Linha 0 | Início | Livre | Livre | Livre |
| Linha 1 | Livre | Bloqueio | Livre | Livre |
| Linha 2 | Livre | Bloqueio | Livre | Livre |
| Linha 3 | Livre | Livre | Livre | Meta |

Ações inválidas mantêm o agente no mesmo estado. Cada transição custa -1, exceto a chegada à meta, que rende +10. Um caminho mínimo tem seis movimentos, cinco recompensas -1 e uma +10; retorno não descontado = 5. Com gamma=0,95, o retorno descontado é aproximadamente 3,21. O código acumula retorno não descontado para os relatórios, embora use gamma nas atualizações.

A tabela possui 16 linhas e quatro colunas, incluindo posições bloqueadas e terminal que não são estados de decisão visitados durante o treino. Empates greedy são resolvidos aleatoriamente na execução; a seta do mapa textual usa a primeira ação máxima apenas para exibição.

## Protocolo experimental

| Parâmetro | Valor padrão | Experimento |
|---|---:|---|
| alpha | 0,3 | Comparar 0,1 e 0,7 |
| gamma | 0,95 | Comparar 0 e 0,95 |
| epsilon | 0,25 | Comparar 0,05 e 0,4 |
| Episódios | 3000 | Comparar orçamento menor |
| Limite de passos | 30 | Manter fixo na comparação |

Execute os comandos do README e registre sementes, parâmetros, curva de retorno, taxa de sucesso e retorno médio em avaliação. O script compara a política treinada com uma política aleatória, usando episódios separados sem atualização de Q. Compare várias sementes e reporte dispersão. Não confunda limite de passos com terminal natural: o código interrompe o episódio por orçamento, mas só elimina bootstrap na chegada à meta. A convergência teórica exige hipóteses como visitas suficientes e taxas de aprendizagem apropriadas; alpha constante e treino finito não garantem ótimo geral.

## Revisão e erros frequentes

- [ ] Distingo estado, ação, recompensa, retorno e política.
- [ ] Calculo retorno descontado e atualização Q.
- [ ] Explico o efeito de alpha, gamma e epsilon.
- [ ] Distingo exploração de avaliação greedy.
- [ ] Identifico terminal e truncamento.
- [ ] Comparo a política aprendida com uma referência aleatória.

Não confunda recompensa com rótulo supervisionado, não atualize Q durante avaliação e não interprete uma única trajetória como prova de convergência.

## Referências

- Sutton, R.; Barto, A. Reinforcement Learning: An Introduction. 2. ed., 2018. http://incompleteideas.net/book/the-book-2nd.html
- Watkins, C.; Dayan, P. Q-learning. Machine Learning, 1992. https://doi.org/10.1007/BF00992698

[Slides](https://github.com/tiagofga/ec-ia/tree/main/aulas/extra-02-reforco) · [Código Python](https://github.com/tiagofga/ec-ia/tree/main/exemplos/extra-02-reforco)

[Estudo guiado](../../estudos-guiados/extra-02-reforco/README.md) · [Pseudocódigos](https://github.com/tiagofga/ec-ia/tree/main/pseudoalgoritmos/extra-02-reforco)

[Laboratório interativo](../../visualizacoes/extra-02-reforco/README.md)

[Exercícios de fixação](../../exercicios/extra-02-reforco/README.md)
