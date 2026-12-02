"""El problema de las 8 reinas como búsqueda local (capítulo 05).

Estado completo: una reina por columna; el estado es una tupla con la fila de cada reina.
Costo h: número de pares de reinas que se atacan (misma fila o misma diagonal). La meta es h = 0.
Vecinos: mover una sola reina a otra fila de su misma columna (8 · 7 = 56 vecinos).
"""
from __future__ import annotations

import random

N = 8
MAX_PARES = N * (N - 1) // 2   # 28 pares posibles


def conflictos(estado) -> int:
    """Pares de reinas que se atacan."""
    n = len(estado)
    total = 0
    for i in range(n):
        for j in range(i + 1, n):
            if estado[i] == estado[j] or abs(estado[i] - estado[j]) == j - i:
                total += 1
    return total


def aptitud(estado) -> int:
    """Para el algoritmo genético: pares que NO se atacan (28 es una solución)."""
    n = len(estado)
    return n * (n - 1) // 2 - conflictos(estado)


def vecinos(estado):
    n = len(estado)
    for col in range(n):
        for fila in range(n):
            if fila != estado[col]:
                yield estado[:col] + (fila,) + estado[col + 1:]


def vecino_al_azar(estado, rng: random.Random):
    n = len(estado)
    col = rng.randrange(n)
    fila = rng.choice([f for f in range(n) if f != estado[col]])
    return estado[:col] + (fila,) + estado[col + 1:]


def al_azar(rng: random.Random, n: int = N):
    return tuple(rng.randrange(n) for _ in range(n))


def dibujar(estado) -> str:
    n = len(estado)
    return "\n".join(" ".join("Q" if estado[c] == f else "." for c in range(n)) for f in range(n))
