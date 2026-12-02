"""Búsqueda local (capítulo 05): ascenso de colinas, recocido simulado, haz local y algoritmo genético.

Los algoritmos son genéricos: reciben funciones del problema (costo, vecinos, estado al azar...)
y un generador de números aleatorios con semilla, para que cada corrida dé las mismas cifras.
Aquí se MINIMIZA un costo (por ejemplo, pares de reinas que se atacan); «ascenso de colinas»
es el nombre clásico aunque bajemos hacia el costo 0.
Referencia: Russell y Norvig, AIMA 4.ª ed., sección 4.1.
"""
from __future__ import annotations

import math
import random
from dataclasses import dataclass, field


@dataclass
class ResultadoLocal:
    estado: tuple
    costo: float
    pasos: int = 0          # movimientos (o generaciones) realizados
    evaluaciones: int = 0   # veces que se calculó el costo
    reinicios: int = 0
    historia: list = field(default_factory=list)   # costo (o aptitud) después de cada paso

    @property
    def exito(self) -> bool:
        return self.costo == 0


def ascenso_colinas(inicial, costo, vecinos, rng: random.Random, laterales: int = 0) -> ResultadoLocal:
    """Ascenso de colinas por la máxima pendiente (steepest ascent).

    En cada paso mira todos los vecinos y se mueve al mejor (empates al azar). Se detiene cuando
    ningún vecino mejora: un mínimo local, que puede no ser la solución. `laterales` permite
    hasta ese número de movimientos seguidos a un vecino igual de bueno (para cruzar mesetas).
    """
    actual, c_actual = inicial, costo(inicial)
    r = ResultadoLocal(actual, c_actual, evaluaciones=1, historia=[c_actual])
    seguidos = 0
    while c_actual > 0:
        mejores, c_mejor = [], math.inf
        for v in vecinos(actual):
            c = costo(v)
            r.evaluaciones += 1
            if c < c_mejor:
                mejores, c_mejor = [v], c
            elif c == c_mejor:
                mejores.append(v)
        if c_mejor > c_actual or (c_mejor == c_actual and seguidos >= laterales):
            break
        seguidos = seguidos + 1 if c_mejor == c_actual else 0
        actual, c_actual = rng.choice(mejores), c_mejor
        r.pasos += 1
        r.historia.append(c_actual)
    r.estado, r.costo = actual, c_actual
    return r


def con_reinicios(al_azar, costo, vecinos, rng: random.Random, max_reinicios: int = 1000,
                  laterales: int = 0) -> ResultadoLocal:
    """Ascenso de colinas con reinicios aleatorios: si se atasca, empieza de nuevo desde otro lugar."""
    total_pasos = total_eval = 0
    for i in range(max_reinicios + 1):
        r = ascenso_colinas(al_azar(rng), costo, vecinos, rng, laterales)
        total_pasos += r.pasos
        total_eval += r.evaluaciones
        if r.exito:
            break
    r.reinicios, r.pasos, r.evaluaciones = i, total_pasos, total_eval
    return r


def recocido_simulado(inicial, costo, vecino_al_azar, rng: random.Random, temperatura: float = 2.0,
                      enfriamiento: float = 0.995, minima: float = 1e-3, max_pasos: int = 100_000) -> ResultadoLocal:
    """SIMULATED-ANNEALING: elige un vecino al azar; si no empeora, lo acepta; si empeora en delta,
    lo acepta con probabilidad e^(-delta/T). La temperatura baja en cada paso: T <- T * enfriamiento.

    Con T alta acepta casi todo (explora); con T baja casi nunca empeora (se vuelve ascenso de colinas).
    Termina al llegar a costo 0, cuando T baja de `minima` o tras `max_pasos`.
    """
    actual, c_actual = inicial, costo(inicial)
    r = ResultadoLocal(actual, c_actual, evaluaciones=1, historia=[c_actual])
    t = temperatura
    while c_actual > 0 and t > minima and r.pasos < max_pasos:
        siguiente = vecino_al_azar(actual, rng)
        c_sig = costo(siguiente)
        r.evaluaciones += 1
        delta = c_sig - c_actual
        if delta <= 0 or rng.random() < math.exp(-delta / t):
            actual, c_actual = siguiente, c_sig
        r.pasos += 1
        r.historia.append(c_actual)
        t *= enfriamiento
    r.estado, r.costo = actual, c_actual
    return r


def haz_local(al_azar, costo, vecinos, rng: random.Random, k: int = 4, max_pasos: int = 1000,
              paciencia: int = 50) -> ResultadoLocal:
    """LOCAL-BEAM-SEARCH: guarda k estados; en cada paso junta todos los vecinos de los k y se queda
    con los k mejores. A diferencia de k ascensos independientes, los k estados comparten información.
    Se detiene en la meta o tras `paciencia` pasos sin mejorar el mejor costo.
    """
    haz = [al_azar(rng) for _ in range(k)]
    evaluaciones = k
    mejor = min(haz, key=costo)
    r = ResultadoLocal(mejor, costo(mejor), historia=[costo(mejor)])
    sin_mejora = 0
    for paso in range(1, max_pasos + 1):
        candidatos = sorted({v for s in haz for v in vecinos(s)})
        evaluados = sorted((costo(v), rng.random(), v) for v in candidatos)
        evaluaciones += len(evaluados)
        haz = [v for _, _, v in evaluados[:k]]
        c = evaluados[0][0]
        r.historia.append(c)
        r.pasos = paso
        if c < r.costo:
            r.estado, r.costo = haz[0], c
            sin_mejora = 0
        else:
            sin_mejora += 1
        if r.costo == 0 or sin_mejora >= paciencia:
            break
    r.evaluaciones = evaluaciones
    return r


def genetico(al_azar, aptitud, cruzar, mutar, rng: random.Random, poblacion: int = 20,
             prob_mutacion: float = 0.1, max_generaciones: int = 1000, aptitud_meta=None,
             elite: int = 0) -> ResultadoLocal:
    """GENETIC-ALGORITHM: una población de individuos; los padres se eligen con probabilidad
    proporcional a su aptitud, se cruzan y el hijo muta con cierta probabilidad.

    `elite`: cuántos de los mejores pasan intactos a la generación siguiente (elitismo; 0 es la
    versión del libro). Con elitismo el mejor individuo nunca se pierde.

    El `costo` del resultado es aptitud_meta - aptitud del mejor (0 si alcanzó la meta). Sin
    aptitud_meta corre todas las generaciones y el costo queda en infinito (usa .estado).
    """
    pob = [al_azar(rng) for _ in range(poblacion)]
    meta = aptitud_meta if aptitud_meta is not None else math.inf
    mejor = max(pob, key=aptitud)
    r = ResultadoLocal(mejor, meta - aptitud(mejor), historia=[aptitud(mejor)])
    evaluaciones = 0
    for gen in range(1, max_generaciones + 1):
        pesos = [aptitud(x) for x in pob]
        evaluaciones += len(pob)
        if sum(pesos) == 0:
            pesos = [1] * len(pob)
        nueva = sorted(pob, key=aptitud, reverse=True)[:elite]
        while len(nueva) < poblacion:
            x, y = rng.choices(pob, weights=pesos, k=2)
            hijo = cruzar(x, y, rng)
            if rng.random() < prob_mutacion:
                hijo = mutar(hijo, rng)
            nueva.append(hijo)
        pob = nueva
        m = max(pob, key=aptitud)
        if aptitud(m) > aptitud(r.estado):
            r.estado = m
        r.costo = meta - aptitud(r.estado)
        r.historia.append(aptitud(m))
        r.pasos = gen
        if r.costo <= 0:
            break
    r.evaluaciones = evaluaciones
    return r


def cruce_un_punto(x, y, rng: random.Random):
    """Cruce de un punto: el principio de un padre y el final del otro."""
    c = rng.randrange(1, len(x))
    return x[:c] + y[c:]
