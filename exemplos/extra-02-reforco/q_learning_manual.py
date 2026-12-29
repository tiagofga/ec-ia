"""Q-Learning tabular com biblioteca padrão, na grade da prática."""
from random import Random

ACOES = ((-1, 0), (0, 1), (1, 0), (0, -1))
META = (3, 3)
BLOQUEIOS = {(1, 1), (2, 1)}


def passo(s, a):
    dr, dc = ACOES[a]
    p = (s[0]+dr, s[1]+dc)
    if not all(0 <= v < 4 for v in p) or p in BLOQUEIOS:
        p = s
    return p, 10.0 if p == META else -1.0, p == META


def escolher(valores, epsilon, rng):
    if rng.random() < epsilon:
        return rng.randrange(4)
    return rng.choice([i for i, v in enumerate(valores) if v == max(valores)])


def atualizar(q, s, a, r, prox, terminal, alpha, gamma):
    alvo = r if terminal else r + gamma * max(q[prox])
    q[s][a] += alpha * (alvo - q[s][a])


def episodio(q, rng, limite=30, epsilon=0.0, treinar=False,
             alpha=0.3, gamma=0.95):
    s, retorno = (0, 0), 0.0
    for t in range(1, limite+1):
        a = escolher(q[s], epsilon, rng)
        prox, r, fim = passo(s, a)
        if treinar:
            atualizar(q, s, a, r, prox, fim, alpha, gamma)
        retorno += r
        s = prox
        if fim:
            return retorno, True, t
    return retorno, False, limite


def treinar(episodios=3000, seed=42, alpha=0.3, gamma=0.95,
            epsilon=0.25, limite=30):
    if episodios < 1 or limite < 1 or not 0 < alpha <= 1 or not (
            0 <= gamma <= 1 and 0 <= epsilon <= 1):
        raise ValueError("Parâmetros inválidos.")
    q = {(i, j): [0.0]*4 for i in range(4) for j in range(4)}
    rng = Random(seed)
    for _ in range(episodios):
        episodio(q, rng, limite, epsilon, True, alpha, gamma)
    return q


def avaliar(q, seed=43, n=200, limite=30, epsilon=0.0):
    if n < 1 or limite < 1 or not 0 <= epsilon <= 1:
        raise ValueError("Parâmetros inválidos.")
    rng = Random(seed)
    resultados = [episodio(q, rng, limite, epsilon) for _ in range(n)]
    return (sum(r[0] for r in resultados)/n,
            sum(r[1] for r in resultados)/n,
            sum(r[2] for r in resultados)/n)


if __name__ == "__main__":
    q = treinar()
    print("Retorno, sucesso, passos:", avaliar(q))
    print("Referência aleatória:", avaliar(q, epsilon=1.0))
