"""El 8-puzzle (capítulos 02 y 04): ocho fichas y un hueco en un tablero de 3 x 3.

El estado es una tupla de 9 números leída por filas; 0 es el hueco. La meta es

    1 2 3
    4 5 6
    7 8 .

La acción mueve el hueco arriba, abajo, a la izquierda o a la derecha (es decir, desliza la
ficha vecina hacia el hueco). Solo la mitad de las 9! = 362 880 permutaciones son alcanzables
desde la meta: 181 440 estados.
"""
from __future__ import annotations

import random
from collections import deque

from .nucleo import Problema

META = (1, 2, 3, 4, 5, 6, 7, 8, 0)
MOVIMIENTOS = (("arriba", -3), ("abajo", 3), ("izquierda", -1), ("derecha", 1))


def vecinos(estado):
    """Lista de (acción, estado siguiente)."""
    i = estado.index(0)
    fila, col = divmod(i, 3)
    salida = []
    for accion, delta in MOVIMIENTOS:
        if accion == "arriba" and fila == 0 or accion == "abajo" and fila == 2:
            continue
        if accion == "izquierda" and col == 0 or accion == "derecha" and col == 2:
            continue
        j = i + delta
        s = list(estado)
        s[i], s[j] = s[j], s[i]
        salida.append((accion, tuple(s)))
    return salida


def fuera_de_lugar(estado, meta=META) -> int:
    """h1: cuántas fichas (sin contar el hueco) no están en su casilla. Admisible."""
    return sum(1 for a, b in zip(estado, meta) if a != 0 and a != b)


def distancia_manhattan(estado, meta=META) -> int:
    """h2: suma de las distancias Manhattan de cada ficha a su casilla meta. Admisible y mejor que h1."""
    pos_meta = {v: divmod(i, 3) for i, v in enumerate(meta)}
    total = 0
    for i, v in enumerate(estado):
        if v:
            f, c = divmod(i, 3)
            fm, cm = pos_meta[v]
            total += abs(f - fm) + abs(c - cm)
    return total


HEURISTICAS = {"cero": lambda s, m=META: 0, "fuera_de_lugar": fuera_de_lugar, "manhattan": distancia_manhattan}


class Puzzle8(Problema):
    def __init__(self, inicial, meta=META, heuristica="manhattan"):
        super().__init__(tuple(inicial), tuple(meta))
        self._h = HEURISTICAS[heuristica] if isinstance(heuristica, str) else heuristica

    def sucesores(self, estado):
        return [(a, s, 1) for a, s in vecinos(estado)]

    def h(self, estado):
        return self._h(estado, self.meta)


def profundidades(meta=META):
    """Búsqueda en anchura desde la meta: devuelve {estado: distancia óptima a la meta}.

    Recorre los 181 440 estados alcanzables (unos segundos). Sirve para elegir instancias con una
    profundidad de solución exacta y para medir el espacio de estados.
    """
    dist = {meta: 0}
    cola = deque([meta])
    while cola:
        s = cola.popleft()
        for _, t in vecinos(s):
            if t not in dist:
                dist[t] = dist[s] + 1
                cola.append(t)
    return dist


def instancias(profundidad: int, cuantas: int, semilla: int = 0, dist=None):
    """Elige al azar (con semilla fija) `cuantas` instancias cuya solución óptima tiene esa profundidad."""
    dist = dist or profundidades()
    candidatas = sorted(s for s, d in dist.items() if d == profundidad)
    rng = random.Random(semilla)
    return rng.sample(candidatas, min(cuantas, len(candidatas)))


def dibujar(estado) -> str:
    return "\n".join(" ".join(str(v) if v else "." for v in estado[f * 3:f * 3 + 3]) for f in range(3))
