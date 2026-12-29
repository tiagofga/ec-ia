"""Material complementar: agrupamento K-Means sem uso dos rótulos."""
import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from sklearn.cluster import KMeans
from sklearn.datasets import load_breast_cancer
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


def main():
  parser = argparse.ArgumentParser()
  parser.add_argument('--k', type=int, default=2)
  parser.add_argument('--seed', type=int, default=42)
  parser.add_argument('--n-init', type=int, default=10)
  parser.add_argument('--sem-escala', action='store_true')
  parser.add_argument('--saida', default='resultados_kmeans')
  args = parser.parse_args()
  if args.k < 2 or args.n_init < 1:
    parser.error('Use k >= 2 e n-init >= 1.')
  out = Path(args.saida)
  out.mkdir(parents=True, exist_ok=True)
  X = load_breast_cancer().data  # Sem acessar .target no treinamento.
  if args.k >= len(X):
    parser.error('k deve ser menor que o numero de amostras.')
  X_fit = X if args.sem_escala else StandardScaler().fit_transform(X)
  modelo = KMeans(n_clusters=args.k, n_init=args.n_init, random_state=args.seed)
  grupos = modelo.fit_predict(X_fit)
  n_grupos = len(np.unique(grupos))
  sil = silhouette_score(X_fit, grupos) if 2 <= n_grupos < len(X) else float('nan')
  print(f'k={args.k}; seed={args.seed}; padronizacao={not args.sem_escala}')
  print(f'Inercia={modelo.inertia_:.3f}; silhouette={sil:.4f}')
  print('Tamanho dos grupos:', np.bincount(grupos, minlength=args.k))
  np.savetxt(out / 'grupos.csv', grupos, delimiter=',', fmt='%d', header='cluster', comments='')

  ks = range(2, min(9, len(X) - 1))
  inercias, silhouettes = [], []
  for k in ks:
    m = KMeans(n_clusters=k, n_init=args.n_init, random_state=args.seed)
    labels = m.fit_predict(X_fit)
    inercias.append(m.inertia_)
    silhouettes.append(silhouette_score(X_fit, labels))

  fig, ax = plt.subplots()
  ax.plot(list(ks), inercias, marker='o')
  ax.set(xlabel='Número de grupos k', ylabel='Inércia', title='K-Means: método do cotovelo')
  fig.tight_layout()
  fig.savefig(out / 'cotovelo.png', dpi=160)
  plt.close(fig)

  fig, ax = plt.subplots()
  ax.plot(list(ks), silhouettes, marker='o')
  ax.set(xlabel='Número de grupos k', ylabel='Silhouette média', title='K-Means: silhouette')
  fig.tight_layout()
  fig.savefig(out / 'silhouette.png', dpi=160)
  plt.close(fig)

  proj = PCA(n_components=2).fit_transform(X_fit)
  fig, ax = plt.subplots()
  pontos = ax.scatter(proj[:, 0], proj[:, 1], c=grupos, s=15, cmap='viridis')
  fig.colorbar(pontos, ax=ax, label='ID do cluster (arbitrário)')
  ax.set(xlabel='Primeira componente principal', ylabel='Segunda componente principal',
         title='Projeção PCA 2D: K-Means ajustado em todos os atributos')
  fig.tight_layout()
  fig.savefig(out / 'clusters_pca.png', dpi=160)
  plt.close(fig)
  print('Resultados salvos em:', out)


if __name__ == '__main__':
  main()
