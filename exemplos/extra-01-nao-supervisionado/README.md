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
