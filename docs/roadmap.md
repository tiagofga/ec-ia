# Roadmap de desenvolvimento do EC-IA

O roadmap apresenta os próximos materiais planejados para a disciplina. **Planejado** não significa publicado. Os marcos podem ser ajustados conforme o andamento das aulas e a revisão pedagógica.

## Marco consolidado - v0.13.0

**Concluído:** materiais públicos das Aulas 00 a 15, revisão das notas visuais, estudos guiados, pseudocódigos, exemplos Python, laboratórios interativos, seis simulados e refatoração do build. A [release v0.13.0](https://github.com/tiagofga/EC-IA/releases/tag/v0.13.0) foi publicada em 16/11/2026.

A publicação dos materiais já consolidados pode ser consultada nas [aulas](aulas/index.md) e nas [visualizações](visualizacoes/index.md).

## Atualização das Aulas 14 e 15

Os PDFs de teoria e prática e os materiais complementares foram integrados à branch principal. A refatoração do build também foi integrada.

| Recurso | Aula 14 - Sistemas Imunológicos | Aula 15 - Ensemble |
|---|---|---|
| Teoria e prática | Integrados à main | Integrados à main |
| Notas visuais | Integradas à main | Integradas à main |
| Estudos guiados | Integrados à main | Integrados à main |
| Pseudocódigos | Integrados à main | Integrados à main |
| Visualizações | Integradas à main | Integradas à main |
| Exemplos Python | Integrados e testados | Integrados e testados |

Os recursos das Aulas 14 e 15 e os três simulados da Prova 2 foram integrados à main e incluídos na release.

## Revisões e próximas etapas

| Etapa | Situação | Escopo e critério de conclusão |
|---|---|---|
| Notas 08 a 11 | Integradas à main | Diagramas específicos de DT, KNN, SVM/PCA e comparação; exemplos numéricos e revisão ativa |
| Notas 12 e 13 | Integradas à main | Refinamento dos diagramas de AG, ACO e BPSO, preservando os conceitos e exemplos |
| README principal | Integrado à main | Catálogo completo, percurso didático e disponibilidade dos recursos |
| Visualizações 14 e 15 | Integradas à main | NSA, CLONALG e mecanismos ensemble com parâmetros, estados e decisões interpretáveis; comparação integrada de AG, ACO, BPSO e CLONALG com orçamento comum |
| Exemplos Python 14 e 15 | Integrados à main | Códigos das práticas, instruções de execução, dependências, sementes e testes |
| Simulados - Prova 2 | Integrados à main | Três simulados das Aulas **05 a 12**, com oito questões cada e enunciados sem gabaritos |
| Padronização documental | Integrada à main | Documentação principal, página inicial e sincronização das cópias utilizadas pelo MkDocs |
| Consolidação das Aulas 14 e 15 | Integrada à main | Revisão de links, exemplos, build estrito e PR |
| Tag e release | Publicadas | v0.13.0, em 16/11/2026 |
| Manutenção pedagógica | Contínua | Revisão dos materiais, inspeção dos laboratórios e ajustes conforme necessidades didáticas |

## Conteúdos extras em integração

Os tópicos abaixo complementam a formação, após o conteúdo regular das Aulas 00 a 15. São opcionais e independentes da Prova 2 e do Trabalho 02; a oferta depende do tempo disponível no semestre.

| Ordem | Conteúdo | Situação | Escopo |
|---:|---|---|---|
| 1 | Aprendizagem não supervisionada - K-means | Implementado na branch; validação pendente | Agrupamento, centroides, distância, escolha de k, inicialização e limitações; teoria e implementação em Python |
| 2 | Introdução à aprendizagem por reforço | Implementado na branch; validação pendente | Agente, ambiente, estados, ações, recompensas, política, exploração e aproveitamento; abordagem conceitual e implementação tabular proposta |

O primeiro extra conecta a aprendizagem supervisionada ao agrupamento de dados sem rótulos, com um exemplo prático de K-means. O segundo retoma os conceitos de agentes e tomada de decisão para apresentar a aprendizagem a partir de interações e recompensas. Prevê-se aprofundamento introdutório com implementação tabular, sem métodos profundos nesta etapa.

## Modernização acadêmica e técnica - horizonte v1.0.0

Referências: [AEDS](https://github.com/tiagofga/Estruturas-de-Dados-e-Algoritmos-em-C) para identidade e profundidade editorial e [PROG](https://github.com/tiagofga/computer-programming) para infraestrutura e governança. Preservar o histórico, URLs, materiais e avaliações existentes. As etapas abaixo representam o horizonte de modernização; os extras possuem implementação inicial na branch da issue #58.

| Etapa | Entrega | Critério de conclusão |
|---|---|---|
| 01 | Auditoria | Inventário de páginas, PDFs, código, visualizadores, dependências e workflows |
| 02 | Padrão editorial | PADRAO_EDITORIAL.md e matriz curricular das aulas 00 a 15 e extras 01 e 02 |
| 03 | Identidade visual | Alinhamento com AEDS e PROG, responsividade, temas e acessibilidade |
| 04 | CI e governança | Build estrito, testes Python e JS, auditoria de dependências, CodeQL, Dependabot, proteção de main e revisão por PR |
| 05 | Navegação | Organização por conteúdo com preservação dos catálogos e links existentes |
| 06 | Capítulo piloto | Validar profundidade, exemplos resolvidos e visualizações antes de expandir |
| 07 | Fundamentos, busca e lógica | Capítulos completos e práticas Python/Prolog |
| 08 | Aprendizagem supervisionada | Fundamentação matemática, implementação e avaliação experimental |
| 09 | Computação natural e ensembles | Revisão e aprofundamento das aulas existentes |
| 10 | Extra 01 | Aprendizagem não supervisionada: teoria, código, laboratório e exercícios |
| 11 | Extra 02 | Aprendizagem por reforço: teoria, código, laboratório e exercícios |
| 12 | Livro e laboratórios | Integração dos capítulos, testes e revisão pedagógica |
| 13 | Internacionalização | PT/EN, preservando português como idioma principal |
| 14 | Release v1.0.0 | Revisão integral, changelog, build e aprovação antes da tag |

### Profundidade editorial

Cada capítulo deve ser autossuficiente: objetivos, pré-requisitos, motivação, teoria, formulação matemática, pseudocódigo, exemplos resolvidos, implementação, complexidade quando pertinente, limitações, aplicações, visualizações, exercícios progressivos e referências. Usar como referência 1.000 a 2.000 palavras para introduções, 2.000 a 3.500 para capítulos intermediários e 3.500 a 6.000 para capítulos avançados, sem preenchimento artificial. Experimentos devem registrar dependências, sementes, protocolo de avaliação e prevenção de vazamento de dados quando aplicável.

### Extra 01 - Aprendizagem não supervisionada

- Preservar os slides fornecidos como referência canônica; integrar PDF, capítulo, notas, estudo guiado e exercícios.
- Representação, escala, distâncias, BSAS, K-Means, K-Means++, agrupamento hierárquico e DBSCAN.
- Função objetivo, convergência, complexidade, inércia, cotovelo, silhouette; ARI e NMI como ampliação proposta.
- Implementação manual e scikit-learn; estudo Breast Cancer Wisconsin sem rótulos no ajuste; PCA apenas para visualização no experimento original.
- Visualizadores de centroides, escala, dendrogramas e densidade; testes de código e reprodutibilidade.

### Extra 02 - Aprendizagem por reforço

- Integrar os slides fornecidos, capítulo, notas, estudo guiado e exercícios.
- Agente, ambiente, estados, ações, recompensas, política, retorno descontado, exploração e aproveitamento.
- Ampliação proposta: processos de decisão de Markov, equações de Bellman, Q-learning tabular, exemplo manual e implementação Python em ambiente discreto.
- Visualizador de GridWorld, política, valores e evolução do aprendizado; testar sementes e distinguir recompensa de avaliação.
- Confirmar aderência ao PDF original durante a auditoria; métodos profundos ficam fora do escopo inicial.

As duas aulas permanecem complementares, sem mudança automática da carga horária, provas ou trabalhos. A inclusão no roadmap não equivale à publicação. Não alterar main diretamente nem realizar auto-merge. A identidade institucional atual será validada durante a migração, preservando referências históricas.

## Qualidade das notas visuais

A revisão das notas das Aulas 08 a 13 foi uma etapa de **aprimoramento** dos materiais já publicados, sem alteração automática dos slides ou das avaliações.

1. **Aulas 08 a 11:** substituir fluxogramas genéricos por representações específicas dos algoritmos e aprofundar o raciocínio de cada método.
2. **Aulas 12 e 13:** preservar o conteúdo técnico e os exemplos resolvidos, aprimorando a comunicação visual e a relação entre os mecanismos.
3. **Aulas 14 e 15:** utilizar o padrão revisado como referência para novas notas, mantendo continuidade com as anteriores.

Critérios de revisão: pergunta central, mapa conceitual próprio, exemplos progressivos com decisões justificadas, fórmulas quando pertinentes, relação com implementação, limitações, perguntas de interpretação, síntese e conexão com a aula seguinte. A revisão deve verificar legibilidade, acessibilidade e coerência com os materiais canônicos aprovados.

## Sequência de integração

```mermaid
flowchart TD
  A["v0.12.0 - Aulas 00 a 13"] --> B["PDFs 14 e 15"]
  B --> C["Notas 08 a 15 e README"]
  C --> D["Estudos guiados 14 e 15"]
  D --> E["Pseudocódigos 14 e 15"]
  E --> F["Exemplos Python"]
  F --> G["Visualizações"]
  G --> H["PR e validação"]
  H --> I["Tag e release v0.13.0"]
  A --> J["Simulados Prova 2 - Aulas 05 a 12"]
  J --> I
  I --> K["Extra: K-means (teoria e implementação)"]
  K --> L["Extra: aprendizagem por reforço (teoria e prática)"]
  classDef done fill:#e1f2f0,stroke:#20766c,color:#12463f;
  classDef pending fill:#fff0d7,stroke:#ad7321,color:#71460c;
  class A,B,C,D,E,F,G,H,I,J done;
  class K,L pending;
```

Verde indica etapas concluídas; amarelo indica conteúdos extras ainda não publicados. Os simulados seguem uma trilha independente, sem alterar o escopo definido para a Prova 2.

## Diretrizes de publicação

- Preservar a identidade visual e o padrão de teoria/prática aprovado nas Aulas 12 e 13.
- Utilizar exemplos articulados ao Trabalho 02, mantendo a mesma formulação quando o objetivo for comparar métodos.
- Separar materiais públicos das soluções de referência, gabaritos e fontes restritas.
- Manter código com indentação de dois espaços por nível e sementes explícitas nos experimentos.
- Desenvolver em branches, revisar por Pull Request e atualizar documentação e changelog antes de criar tag e Release.
- Não atribuir datas nem status de publicação antes da efetiva disponibilização.

Este roadmap informa a evolução planejada do repositório e não substitui o cronograma oficial da disciplina.

## Expansão dos exercícios de fixação

Após a validação e integração da issue #58, abrir uma issue e PR próprios para as Aulas 01 a 15. Aplicar o padrão editorial do banco piloto, adaptar a quantidade ao tema e preservar listas, simulados e avaliações. Dendrogramas e visualização de densidade permanecem ampliações futuras do Extra 01.
