"""El problema de buscar una ruta en la ciudad de R-1 (capítulos 02 a 04)."""
from __future__ import annotations

from mundo.ciudad import Ciudad

from .nucleo import Problema


def manhattan(a, b) -> int:
    """Distancia Manhattan: cuadras en x más cuadras en y, como si no hubiera calles cerradas."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


class ProblemaRuta(Problema):
    """Ir de un cruce a otro por calles abiertas, pagando el costo de cada calle.

    heuristica: 'manhattan' (distancia Manhattan por el costo mínimo de una calle: admisible),
                'cero' (sin información) o una función h(cruce, meta).
    costos: 'mapa' usa el costo de cada calle; 'pasos' cuenta 1 por calle (solo importa el número
            de cuadras).
    """

    def __init__(self, ciudad: Ciudad, origen, destino, heuristica="manhattan", costos="mapa"):
        super().__init__(tuple(origen), tuple(destino))
        self.ciudad = ciudad
        self.costos = costos
        self.minimo = 1 if costos == "pasos" else ciudad.costo_minimo()
        if heuristica == "manhattan":
            self._h = lambda s, m: self.minimo * manhattan(s, m)
        elif heuristica == "cero":
            self._h = lambda s, m: 0
        else:
            self._h = heuristica

    def sucesores(self, estado):
        if self.costos == "pasos":
            return [(d, s, 1) for d, s, _ in self.ciudad.sucesores(estado)]
        return self.ciudad.sucesores(estado)

    def h(self, estado):
        return self._h(estado, self.meta)
