"""Ubicar depósitos en la ciudad de R-1 (capítulo 05): el camino no importa, solo dónde quedan.

Problema: elegir k cruces para poner depósitos de modo que la suma, sobre las seis entregas
A-F, del costo de ruta hasta el depósito más cercano sea mínima. Los costos de ruta son los del
mapa canónico (la ruta más barata por calles abiertas).
"""
from __future__ import annotations

import heapq
import random
from itertools import combinations

from mundo.ciudad import Ciudad


def distancias_desde(ciudad: Ciudad, origen) -> dict:
    """Costo de la ruta más barata desde `origen` a cada cruce (algoritmo de Dijkstra)."""
    dist = {origen: 0}
    cola = [(0, origen)]
    while cola:
        d, n = heapq.heappop(cola)
        if d > dist[n]:
            continue
        for _, v, c in ciudad.sucesores(n):
            if d + c < dist.get(v, float("inf")):
                dist[v] = d + c
                heapq.heappush(cola, (d + c, v))
    return dist


class UbicarDepositos:
    def __init__(self, ciudad: Ciudad | None = None, k: int = 2):
        self.ciudad = ciudad or Ciudad.cargar()
        self.k = k
        self.cruces = self.ciudad.cruces()
        self.puntos = list(self.ciudad.entregas.values())
        # Distancias de cada entrega a todos los cruces (las calles son de doble sentido).
        self.dist = {p: distancias_desde(self.ciudad, p) for p in self.puntos}

    def costo(self, estado) -> int:
        """Suma, sobre las entregas, del costo hasta el depósito más cercano."""
        return sum(min(self.dist[p][d] for d in estado) for p in self.puntos)

    def al_azar(self, rng: random.Random):
        return tuple(sorted(rng.sample(self.cruces, self.k)))

    def vecinos(self, estado):
        """Mover un depósito a un cruce vecino por una calle abierta."""
        for i, d in enumerate(estado):
            for _, v, _ in self.ciudad.sucesores(d):
                if v not in estado:
                    yield tuple(sorted(estado[:i] + (v,) + estado[i + 1:]))

    def vecino_al_azar(self, estado, rng: random.Random):
        return rng.choice(list(self.vecinos(estado)))

    # El algoritmo genético maximiza: la aptitud es positiva y crece cuando baja el costo.
    def aptitud(self, estado) -> float:
        return 1000 / (1 + self.costo(estado))

    def cruzar(self, x, y, rng: random.Random):
        """El hijo toma depósitos de los dos padres (sin repetir)."""
        genes = list(dict.fromkeys(list(x) + list(y)))
        rng.shuffle(genes)
        return tuple(sorted(genes[:self.k]))

    def mutar(self, estado, rng: random.Random):
        """Cambia un depósito por un cruce cualquiera de la ciudad."""
        i = rng.randrange(self.k)
        libres = [c for c in self.cruces if c not in estado]
        return tuple(sorted(estado[:i] + (rng.choice(libres),) + estado[i + 1:]))

    def optimo(self):
        """Prueba todas las combinaciones (para k = 2 son 4950) y devuelve la mejor: sirve para comparar."""
        return min(combinations(self.cruces, self.k), key=self.costo)
