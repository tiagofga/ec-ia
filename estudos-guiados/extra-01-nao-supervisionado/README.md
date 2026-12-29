# Estudo guiado - Aprendizagem não supervisionada

Resolva os cálculos antes de consultar a nota visual ou executar os programas. Material complementar, sem alteração das avaliações.

## Objetivos
Interpretar agrupamentos, calcular distâncias, executar K-Means manualmente e avaliar estabilidade sem usar rótulos no ajuste.

## Interpretação
1. Diferencie agrupamento e classificação.
2. Explique por que escala altera a geometria.
3. Compare grupos convexos e regiões conectadas por densidade.
4. Por que os identificadores dos grupos são arbitrários?
5. Diferencie avaliação interna e externa.

## Roteiro 1 - Distâncias
Considere A=(1,2), B=(4,6), C=(1,8). Calcule distâncias euclidianas e Manhattan entre todos os pares. Multiplique o segundo atributo por 10 e repita. Explique a alteração dos vizinhos. Padronize cada coluna usando média e desvio populacional; discuta atributos constantes.

## Roteiro 2 - K-Means
Use pontos 0, 2, 3, 8, 10, 11 e centros iniciais 0 e 3. Registre, a cada iteração, atribuições, médias e inércia. Resolva empates pelo menor índice. Repita com centros 0 e 11. Compare objetivos finais e explique por que convergência não implica ótimo global.

## Roteiro 3 - Inicialização e avaliação
Para os mesmos pontos, escolha 0 como primeiro centro do K-Means++. Calcule as probabilidades do segundo centro a partir das distâncias quadráticas. Para a partição {0,2,3}, {8,10,11}, calcule silhouette do ponto 2 e inércia total. Explique por que k=n não constitui uma solução útil.

## Roteiro 4 - Métodos alternativos
Execute BSAS com limiar 3 e no máximo três grupos, na ordem original e na ordem inversa. Registre os representantes. Construa a sequência de fusões single linkage e complete linkage para 0,2,8,10. Para DBSCAN com eps=2 e min_samples=2, identifique núcleos e grupos desses quatro pontos e de um ponto adicional 20. Discuta o efeito de min_samples=3.

## Roteiro 5 - Prática
Consulte o README do exemplo Python e execute kmeans.py com os parâmetros documentados. Compare k=2,3,4, três sementes previamente escolhidas e dados com e sem escala. Registre parâmetros, inércia, silhouette, tamanhos dos grupos e tempo. Não compare diretamente inércias de espaços com escalas diferentes. Explique por que PCA bidimensional não comprova separação no espaço original.

## Entrega sugerida
Tabela experimental, rastreamento manual, gráfico de agrupamento e discussão de limitações. Não interprete clusters como diagnósticos clínicos.

## Autoavaliação
- [ ] Calculo distâncias e centroides.
- [ ] Interpreto inércia e silhouette.
- [ ] Comparo métodos e identifico limitações.
- [ ] Registro sementes e parâmetros.

[Nota visual](../../notas/extra-01-nao-supervisionado/README.md) · [Exemplos Python](https://github.com/tiagofga/ec-ia/tree/main/exemplos/extra-01-nao-supervisionado)

[Laboratório interativo](../../visualizacoes/extra-01-nao-supervisionado/README.md)

[Exercícios de fixação](../../exercicios/extra-01-nao-supervisionado/README.md)
