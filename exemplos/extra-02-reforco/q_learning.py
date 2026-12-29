"""Q-Learning tabular em uma grade 4x4, para estudo complementar."""
import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

TAM = 4
INICIO = (0, 0)
META = (3, 3)
BLOQUEIOS = {(1, 1), (2, 1)}
ACOES = ((-1, 0), (0, 1), (1, 0), (0, -1))
SETA = ('↑', '→', '↓', '←')


def indice(pos):
  return pos[0] * TAM + pos[1]


def passo(pos, acao):
  dr, dc = ACOES[acao]
  novo = (pos[0] + dr, pos[1] + dc)
  if (not 0 <= novo[0] < TAM or not 0 <= novo[1] < TAM
      or novo in BLOQUEIOS):
    novo = pos
  fim = novo == META
  recompensa = 10.0 if fim else -1.0
  return novo, recompensa, fim


def escolher(q, estado, epsilon, rng):
  if rng.random() < epsilon:
    return int(rng.integers(len(ACOES)))
  maiores = np.flatnonzero(q[estado] == q[estado].max())
  return int(rng.choice(maiores))


def executar_episodio(q, rng, max_passos, epsilon=0.0, treinar=False,
                      alpha=0.3, gamma=0.95):
  pos = INICIO
  retorno = 0.0
  caminho = [pos]
  for t in range(max_passos):
    s = indice(pos)
    acao = escolher(q, s, epsilon, rng)
    prox, recompensa, fim = passo(pos, acao)
    if treinar:
      alvo = recompensa
      if not fim:
        alvo += gamma * np.max(q[indice(prox)])
      q[s, acao] += alpha * (alvo - q[s, acao])
    retorno += recompensa
    pos = prox
    caminho.append(pos)
    if fim:
      return retorno, True, t + 1, caminho
  return retorno, False, max_passos, caminho


def avaliar(q, seed, n=200, passos=30, aleatorio=False):
  rng = np.random.default_rng(seed)
  resultados = [executar_episodio(q, rng, passos, epsilon=1.0 if aleatorio else 0.0)
                for _ in range(n)]
  return (sum(r[1] for r in resultados) / n,
          float(np.mean([r[0] for r in resultados])), resultados[0][3])


def main():
  parser = argparse.ArgumentParser()
  parser.add_argument('--episodios', type=int, default=3000)
  parser.add_argument('--alpha', type=float, default=0.3)
  parser.add_argument('--gamma', type=float, default=0.95)
  parser.add_argument('--epsilon', type=float, default=0.25)
  parser.add_argument('--seed', type=int, default=42)
  parser.add_argument('--passos', type=int, default=30)
  parser.add_argument('--saida', default='resultados_qlearning')
  args = parser.parse_args()
  if args.episodios < 1 or args.passos < 1 or not (0 < args.alpha <= 1) or not (
      0 <= args.gamma <= 1) or not (0 <= args.epsilon <= 1):
    parser.error('Exija episodios/passos positivos, alpha em (0,1], gamma/epsilon em [0,1].')
  out = Path(args.saida)
  out.mkdir(parents=True, exist_ok=True)
  rng = np.random.default_rng(args.seed)
  q = np.zeros((TAM * TAM, len(ACOES)), dtype=float)
  retornos = []
  for ep in range(args.episodios):
    r, _, _, _ = executar_episodio(q, rng, args.passos, epsilon=args.epsilon,
                                   treinar=True, alpha=args.alpha, gamma=args.gamma)
    retornos.append(r)
  tx, medio, caminho = avaliar(q, args.seed + 1, passos=args.passos)
  tx_base, med_base, _ = avaliar(q, args.seed + 2, passos=args.passos, aleatorio=True)
  print(f'Politica treinada: sucesso={tx:.1%}, retorno medio={medio:.2f}')
  print(f'Politica aleatoria: sucesso={tx_base:.1%}, retorno medio={med_base:.2f}')
  print('Mapa de acoes aprendidas (sem empates resolvidos):')
  for linha in range(TAM):
    valores = []
    for col in range(TAM):
      pos = (linha, col)
      if pos in BLOQUEIOS:
        valores.append('X')
      elif pos == META:
        valores.append('M')
      else:
        valores.append(SETA[int(np.argmax(q[indice(pos)]))])
    print(' '.join(valores))
  print('Primeira trajetoria avaliada:', caminho)
  np.savetxt(out / 'q_table.csv', q, delimiter=',', fmt='%.6f')
  intervalo = max(1, min(100, args.episodios // 20))
  valores = np.convolve(retornos, np.ones(intervalo) / intervalo, mode='valid')
  fig, ax = plt.subplots()
  ax.plot(range(intervalo, args.episodios + 1), valores)
  ax.set(xlabel='Episódio', ylabel='Retorno médio móvel', title='Q-Learning: treinamento')
  fig.tight_layout()
  fig.savefig(out / 'retornos.png', dpi=160)
  plt.close(fig)
  print('Resultados salvos em:', out)


if __name__ == '__main__':
  main()
