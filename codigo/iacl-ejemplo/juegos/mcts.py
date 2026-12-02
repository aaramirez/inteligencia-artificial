"""Búsqueda de árbol Monte Carlo (MCTS) con UCT (capítulo 06).

Cada iteración tiene cuatro fases:
  1. selección: bajar por el árbol eligiendo el hijo con mayor UCB1 = Q/N + C·sqrt(ln N_padre / N);
  2. expansión: agregar un hijo nuevo (una jugada todavía no probada);
  3. simulación: jugar al azar desde ahí hasta el final (playout);
  4. retropropagación: sumar el resultado en todos los nodos del camino.
Al final se juega la jugada más visitada. Referencia: Kocsis y Szepesvári (2006), AIMA 4.ª ed., 5.4.
"""
from __future__ import annotations

import math
import random


class NodoMC:
    def __init__(self, estado, padre=None, jugada=None, juego=None):
        self.estado = estado
        self.padre = padre
        self.jugada = jugada
        self.hijos = []
        self.sin_probar = list(juego.acciones(estado)) if not juego.es_terminal(estado) else []
        self.visitas = 0
        self.ganancia = 0.0    # suma de resultados desde el punto de vista de quien jugó para llegar aquí


def mcts(juego, estado, iteraciones: int = 1000, semilla: int = 0, c: float = math.sqrt(2)):
    """Devuelve (mejor jugada, raíz del árbol). raiz.hijos tiene visitas y ganancias por jugada."""
    rng = random.Random(semilla)
    raiz = NodoMC(estado, juego=juego)
    for _ in range(iteraciones):
        nodo = raiz
        # 1. Selección
        while not nodo.sin_probar and nodo.hijos:
            nodo = max(nodo.hijos, key=lambda h: h.ganancia / h.visitas
                       + c * math.sqrt(math.log(nodo.visitas) / h.visitas))
        # 2. Expansión
        if nodo.sin_probar:
            a = nodo.sin_probar.pop(rng.randrange(len(nodo.sin_probar)))
            hijo = NodoMC(juego.resultado(nodo.estado, a), nodo, a, juego)
            nodo.hijos.append(hijo)
            nodo = hijo
        # 3. Simulación al azar
        s = nodo.estado
        while not juego.es_terminal(s):
            s = juego.resultado(s, rng.choice(juego.acciones(s)))
        u = juego.utilidad(s)            # desde MAX: +1, 0 o -1
        # 4. Retropropagación: cada nodo suma desde el punto de vista del jugador que movió hacia él
        while nodo is not None:
            nodo.visitas += 1
            if nodo.padre is not None:
                movio_max = juego.es_max(nodo.padre.estado)
                nodo.ganancia += (u if movio_max else -u) * 0.5 + 0.5   # gana 1, empata 0,5, pierde 0
            nodo = nodo.padre
    mejor = max(raiz.hijos, key=lambda h: h.visitas)
    return mejor.jugada, raiz
