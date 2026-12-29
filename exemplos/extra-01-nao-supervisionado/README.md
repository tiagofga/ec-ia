# Extra 01: aprendizado não supervisionado

Experimento didático com K-Means na base Breast Cancer Wisconsin. Os rótulos clínicos não são usados para ajustar os grupos nem para projetar PCA.

```bash
pip install -r requirements.txt
python kmeans.py
python kmeans.py --k 3
python kmeans.py --k 2 --sem-escala --saida resultados_sem_escala
python kmeans.py --k 2 --n-init 1 --seed 10
```

O script grava `grupos.csv`, `cotovelo.png`, `silhouette.png` e `clusters_pca.png`. A projeção PCA serve apenas à visualização: K-Means é ajustado sobre todos os 30 atributos. As inercias de espaços com escalas distintas não são diretamente comparáveis. Identificadores dos clusters não representam diagnósticos.

## Implementação didática sem dependências

Execute primeiro o algoritmo manual, usando apenas Python 3:

```bash
python kmeans_manual.py
python -m unittest -v test_kmeans_manual.py
```

A implementação usa inicialização aleatória sem reposição de índices, distância euclidiana quadrática, desempate pelo menor índice e preservação de centros vazios. O histórico registra inércia após cada atualização. Compare com a implementação scikit-learn, que utiliza K-Means++ por padrão.

## Reprodutibilidade

Registre a versão do Python, dependências instaladas (`python -m pip freeze`), sementes e parâmetros. Use diretórios de saída distintos para cada condição experimental. Os testes manuais não exigem instalar requirements.txt.
