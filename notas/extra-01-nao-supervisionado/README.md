# Nota visual Extra 01 - Aprendizagem não supervisionada

**Questão central:** como identificar estruturas em dados sem conhecer rótulos?

## Objetivos e pré-requisitos

Revisar vetores, distância, média, variância e PCA (Aulas 09 e 10). Ao final, formular o objetivo do K-Means, executar uma iteração manual, comparar métodos de agrupamento, interpretar métricas e planejar experimentos reproduzíveis.

```mermaid
flowchart TD
 A["Dados sem rótulos"] --> B["Representação e escala"]
 B --> C{"Estrutura esperada"}
 C --> D["Partições: K-Means"]
 C --> E["Hierarquia: dendrograma"]
 C --> F["Densidade: DBSCAN"]
 D --> G["Avaliação e interpretação"]
 E --> G
 F --> G
 G --> H["Revisar hipóteses e estabilidade"]
```

## Representação e distância

Cada observação é um vetor de d atributos. A distância euclidiana é a raiz da soma dos quadrados das diferenças; Manhattan é a soma dos módulos. Minkowski generaliza ambas com expoente p >= 1. K-Means clássico minimiza distâncias euclidianas quadráticas, não Manhattan.

| Atributo | Unidade | Diferença |
|---|---|---:|
| Massa | kg | 2 |
| Altura | cm | 20 |

Sem escala, a distância quadrática é 404. Convertendo altura para metros, torna-se 4,04. A geometria mudou apenas pela unidade. Padronização usa z = (x - média)/desvio-padrão; atributos constantes precisam de tratamento. Outliers podem distorcer média e desvio. A escala deve refletir a pergunta científica.

## K-Means: objetivo e mecanismo

```text
J = Σ_i ||x_i - μ_{c_i}||²
c_i = argmin_j ||x_i - μ_j||²
μ_j = (1/n_j) Σ_{i:c_i=j} x_i
```

J é a inércia; c_i identifica o grupo e μ_j seu centroide. Para atribuições fixas, a média minimiza a soma de quadrados. Para centroides fixos, escolher o mais próximo minimiza cada contribuição. Alternar as etapas não aumenta J, mas pode convergir a um mínimo local. Empates e grupos vazios exigem regras explícitas.

```mermaid
flowchart TD
 A["Inicializar k centroides"] --> B["Atribuir pontos"]
 B --> C["Recalcular médias"]
 C --> D{"Convergiu ou atingiu limite?"}
 D -->|Não| B
 D -->|Sim| E["Retornar grupos e inércia"]
```

### Exemplo resolvido

Considere pontos unidimensionais 0, 2, 8, 10 e centroides iniciais 0 e 8.

| Ponto | Distância² a 0 | Distância² a 8 | Grupo |
|---:|---:|---:|---:|
| 0 | 0 | 64 | 1 |
| 2 | 4 | 36 | 1 |
| 8 | 64 | 0 | 2 |
| 10 | 100 | 4 | 2 |

A inércia inicial é 8. Os novos centroides são 1 e 9. A nova inércia é 1+1+1+1 = 4. As atribuições permanecem estáveis. Os números dos grupos são arbitrários.

Uma execução de Lloyd com n pontos, k grupos, d atributos e t iterações custa aproximadamente O(tnkd), sem contar inicialização e múltiplas execuções. K-Means++ sorteia centros com probabilidade proporcional à distância quadrática ao centro mais próximo já escolhido; melhora a inicialização, sem garantir ótimo global. n_init permite comparar várias inicializações.

## Alternativas

| Método | Mecanismo | Parâmetro | Limitação |
|---|---|---|---|
| BSAS | Agrupamento sequencial por limiar | Distância máxima e limite de grupos | Depende da ordem |
| K-Means | Partição por médias | k | Sensível à escala e formas não convexas |
| Hierárquico aglomerativo | Fusão sucessiva | Ligação e corte | Custo de memória e sensibilidade à ligação |
| DBSCAN | Conectividade por densidade | eps, min_samples | Densidades heterogêneas |

No BSAS, cada ponto é comparado ao representante mais próximo; cria-se grupo se o limiar for excedido e houver capacidade, senão atualiza-se o grupo escolhido. No hierárquico, single linkage usa a menor distância entre pares, complete a maior e average a média. Ward minimiza o aumento da soma de quadrados intragrupo em geometria euclidiana. Para pontos 0, 2, 8, 10, single linkage une primeiro pares separados por 2 e depois os grupos à distância 6. DBSCAN considera núcleo o ponto com pelo menos min_samples vizinhos (incluindo ele próprio) no raio eps; pontos de borda são alcançáveis a partir de núcleos e os demais podem ser ruído. Não exige k previamente.

## Avaliação

Inércia diminui ou permanece constante com k crescente no ótimo global; não basta minimizá-la. O cotovelo é uma heurística visual. Silhouette compara a distância média a(i) ao próprio grupo e a menor distância média b(i) a outro grupo:

```text
s(i) = (b(i) - a(i)) / max(a(i), b(i))
```

Para o ponto 0 do exemplo, a=2 e b=(8+10)/2=9; s=7/9 ≈ 0,778. Valores próximos de 1 indicam separação, próximos de zero indicam fronteira e negativos sugerem atribuição questionável. Grupos unitários recebem zero na convenção do scikit-learn. A métrica requer entre 2 e n-1 grupos. Favorece grupos compactos e separados. ARI e NMI são extensões de avaliação externa quando existe referência independente; não devem orientar o ajuste se o objetivo é avaliar agrupamento sem rótulos.

## Experimento com Breast Cancer Wisconsin

O script kmeans.py usa 569 observações e 30 atributos, sem acessar os rótulos clínicos no ajuste. StandardScaler é aplicado por padrão; PCA com duas componentes serve apenas para visualizar os grupos ajustados no espaço de 30 atributos. A projeção pode ocultar separações. Os identificadores de cluster não são diagnósticos.

Execute conforme o README dos exemplos. Compare k=2 e k=3, depois compare sementes e n_init mantendo a escala fixa. Registre inércia, silhouette, tamanho dos grupos e parâmetros. Ao desativar escala, não compare diretamente inércias de espaços diferentes. Para avaliar generalização a novas observações, ajuste transformações e modelo apenas no conjunto de treino; a exploração descritiva do conjunto completo tem finalidade distinta.

## Revisão e erros frequentes

- [ ] Explico por que agrupamento não é classificação.
- [ ] Calculo atribuições, centroides, inércia e silhouette.
- [ ] Diferencio K-Means, BSAS, hierárquico e DBSCAN.
- [ ] Identifico o efeito da escala, inicialização e outliers.
- [ ] Distingo projeção PCA de ajuste do agrupamento.

Não interprete k como número de classes reais, não escolha grupos apenas pela menor inércia e não use rótulos clínicos para ajustar o experimento.

## Referências

- Lloyd, S. Least squares quantization in PCM. IEEE Transactions on Information Theory, 1982. https://doi.org/10.1109/TIT.1982.1056489
- Rousseeuw, P. Silhouettes: a graphical aid to the interpretation and validation of cluster analysis. 1987. https://doi.org/10.1016/0377-0427(87)90125-7
- [Scikit-learn: clustering](https://scikit-learn.org/stable/modules/clustering.html)

[Slides](https://github.com/tiagofga/ec-ia/tree/main/aulas/extra-01-nao-supervisionado) · [Código Python](https://github.com/tiagofga/ec-ia/tree/main/exemplos/extra-01-nao-supervisionado)

[Estudo guiado](../../estudos-guiados/extra-01-nao-supervisionado/README.md) · [Pseudocódigos](https://github.com/tiagofga/ec-ia/tree/main/pseudoalgoritmos/extra-01-nao-supervisionado)

[Laboratório interativo](../../visualizacoes/extra-01-nao-supervisionado/README.md)

[Exercícios de fixação](../../exercicios/extra-01-nao-supervisionado/README.md)
