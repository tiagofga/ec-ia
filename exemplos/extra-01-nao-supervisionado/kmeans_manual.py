"""K-Means de Lloyd, sem dependências externas."""
from math import isfinite
from random import Random


def distancia2(a, b):
    return sum((x-y)**2 for x, y in zip(a, b))


def ajustar(dados, k, seed=42, max_iter=100, centros=None):
    x = [tuple(map(float, p)) for p in dados]
    if not x or not x[0] or any(len(p) != len(x[0]) or
                                not all(map(isfinite, p)) for p in x):
        raise ValueError("Dados devem formar uma matriz finita não vazia.")
    if not 1 <= k <= len(x) or max_iter < 1:
        raise ValueError("k ou max_iter inválido.")
    c = Random(seed).sample(x, k) if centros is None else [
        tuple(map(float, p)) for p in centros]
    if len(c) != k or any(len(p) != len(x[0]) or
                          not all(map(isfinite, p)) for p in c):
        raise ValueError("Centros inválidos.")

    def atribuir():
        return [min(range(k), key=lambda j: distancia2(p, c[j])) for p in x]

    historico = []
    for _ in range(max_iter):
        grupos = atribuir()
        novos = []
        for j in range(k):
            membros = [p for p, g in zip(x, grupos) if g == j]
            novos.append(tuple(sum(col)/len(membros) for col in zip(*membros))
                         if membros else c[j])
        c = novos
        finais = atribuir()
        inercia = sum(distancia2(p, c[g]) for p, g in zip(x, finais))
        historico.append(inercia)
        if finais == grupos:
            break
    return c, finais, historico


if __name__ == "__main__":
    centros, grupos, historico = ajustar(
        [(0,), (2,), (8,), (10,)], 2, centros=[(0,), (8,)])
    print("Centros:", centros, "Grupos:", grupos, "Inércia:", historico)
