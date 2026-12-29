# Extra 01 - Aprendizagem não supervisionada

Resolva sem consulta inicialmente. Justifique respostas, mostre cálculos e registre parâmetros e resultados dos experimentos. Não há pontuação associada.

## Conceituais

**C01.** Diferencie agrupamento, classificação e redução de dimensionalidade usando um exemplo de sensores industriais.

**C02.** Explique por que os IDs de clusters podem ser permutados sem alterar uma partição.

**C03.** Justifique quando padronizar atributos de unidades diferentes e quando preservar a escala física.

**C04.** Explique por que a média é adequada à função objetivo quadrática do K-Means.

**C05.** Diferencie convergência de ótimo global e explique o papel de n_init.

**C06.** Compare inicialização aleatória e K-Means++ sem pressupor garantia de ótimo.

**C07.** Explique a dependência da ordem no BSAS e o efeito do limite de grupos.

**C08.** Compare single, complete e average linkage em dados com pontos intermediários.

**C09.** Diferencie núcleo, borda e ruído no DBSCAN, incluindo a contagem do próprio ponto.

**C10.** Compare inércia, silhouette e avaliação externa; explique por que PCA não valida clusters.

## Cálculos e rastreamento

**R01.** Para A=(0,0), B=(3,4), C=(6,0), calcule as três distâncias euclidianas e Manhattan. Multiplique Y por 2 e compare os vizinhos de A.

**R02.** Execute Lloyd para pontos 1,3,9,11, com centros 1 e 9. Registre atribuições, médias e inércia antes e depois da atualização.

**R03.** Para pontos 0,1,3, com primeiro centro 0, calcule as probabilidades de escolha do segundo centro pelo K-Means++.

**R04.** Para grupos {0,2} e {6,8}, calcule silhouette de 2 e inércia total com centros nas médias.

**R05.** Execute DBSCAN em 0,1,4,5,10 com eps=1 e min_samples=2; depois repita com min_samples=3. Identifique núcleos, bordas e ruído.

## Implementação e experimentação

**I01.** Execute kmeans_manual.py e adicione um teste de empate entre centros; documente a regra usada.

**I02.** Implemente K-Means++ no código manual em uma cópia; teste repetibilidade e compare a inércia final com inicialização aleatória em cinco sementes.

**I03.** No laboratório, mantenha seed e k fixos e compare escala Y=1 e Y=5. Registre partições e silhouette; não compare diretamente inércias entre espaços.

**I04.** Execute kmeans.py com k=2,3,4 e sementes 0,1,42; use diretórios distintos e reporte média e dispersão de silhouette.

**I05.** Implemente silhouette individual sem biblioteca de ML e compare com scikit-learn em dados pequenos, incluindo grupo unitário.

## Desafios avançados

**D01.** Construa um conjunto não convexo em que DBSCAN seja mais adequado que K-Means. Compare partições e explique limitações da silhouette.

**D02.** Investigue estabilidade por ARI entre partições de cinco sementes, sem usar rótulos clínicos no ajuste. Discuta estabilidade versus validade científica.

**D03.** Proponha protocolo de agrupamento para novos dados de sensores com separação treino/teste, tratamento de outliers e transformações ajustadas somente no treino.

## Autoavaliação

Confira conceitos nas notas; nos cálculos, apresente etapas e unidades; nas implementações, inclua testes e resultados reproduzíveis; nos desafios, justifique escolhas e limitações.

[Respostas numéricas para conferência](respostas.md) · [Nota visual](../../notas/extra-01-nao-supervisionado/README.md) · [Laboratório](../../visualizacoes/extra-01-nao-supervisionado/README.md)
