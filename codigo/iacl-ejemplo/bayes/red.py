"""Red bayesiana pequeña con inferencia exacta por enumeración (capítulo 11).

La red del retraso de una entrega de R-1 (todas las variables son verdadero/falso):

    Lluvia ──> Trafico ──> Retraso <── Averia

    P(Lluvia)                 = 0,20
    P(Trafico | Lluvia)       = 0,70     P(Trafico | no Lluvia) = 0,20
    P(Averia)                 = 0,05
    P(Retraso | Trafico, Averia):
        Trafico  Averia   P(Retraso)
        sí       sí       0,95
        sí       no       0,60
        no       sí       0,90
        no       no       0,05

Cada nodo guarda P(nodo = verdadero | padres). La probabilidad conjunta es el producto de
las tablas: P(L, T, A, R) = P(L) · P(T | L) · P(A) · P(R | T, A).
Referencia: Russell y Norvig, AIMA 4.ª ed., cap. 13 (ENUMERATION-ASK, PRIOR-SAMPLE, REJECTION-SAMPLING).
"""
from __future__ import annotations

import random
from dataclasses import dataclass


@dataclass
class Nodo:
    nombre: str
    padres: tuple
    tabla: dict      # tupla de valores de los padres -> P(nodo = True | padres)

    def p(self, valor: bool, evidencia: dict) -> float:
        clave = tuple(evidencia[pa] for pa in self.padres)
        pv = self.tabla[clave]
        return pv if valor else 1 - pv


class RedBayesiana:
    def __init__(self, nodos):
        self.nodos = list(nodos)                    # en orden topológico (padres antes que hijos)
        self.por_nombre = {n.nombre: n for n in self.nodos}

    @property
    def variables(self):
        return [n.nombre for n in self.nodos]

    def conjunta(self, asignacion: dict) -> float:
        """P de una asignación completa: producto de las tablas."""
        prod = 1.0
        for n in self.nodos:
            prod *= n.p(asignacion[n.nombre], asignacion)
        return prod

    def enumerar(self, consulta: str, evidencia: dict | None = None) -> float:
        """ENUMERATION-ASK: P(consulta = verdadero | evidencia), sumando la conjunta sobre las ocultas."""
        evidencia = evidencia or {}
        if consulta in evidencia:
            return 1.0 if evidencia[consulta] else 0.0
        resultados = {}
        for valor in (True, False):
            resultados[valor] = self._enumerar_todo(self.variables, {**evidencia, consulta: valor})
        total = resultados[True] + resultados[False]
        return resultados[True] / total

    def _enumerar_todo(self, variables, e):
        if not variables:
            return 1.0
        y, resto = variables[0], variables[1:]
        nodo = self.por_nombre[y]
        if y in e:
            return nodo.p(e[y], e) * self._enumerar_todo(resto, e)
        return sum(nodo.p(v, e) * self._enumerar_todo(resto, {**e, y: v}) for v in (True, False))

    def todas(self, evidencia: dict | None = None) -> dict:
        """P(X = verdadero | evidencia) para cada variable X (lo que muestra el laboratorio)."""
        return {v: self.enumerar(v, evidencia) for v in self.variables}

    # ----- muestreo (aproximado) -----------------------------------------------
    def muestra_previa(self, rng: random.Random) -> dict:
        """PRIOR-SAMPLE: sortea cada variable en orden topológico según su tabla."""
        m = {}
        for n in self.nodos:
            m[n.nombre] = rng.random() < n.p(True, m)
        return m

    def rechazo(self, consulta: str, evidencia: dict, n: int = 10_000, semilla: int = 0):
        """REJECTION-SAMPLING: genera n muestras, descarta las que contradicen la evidencia y cuenta.

        Devuelve (estimación, muestras aceptadas).
        """
        rng = random.Random(semilla)
        aceptadas = positivas = 0
        for _ in range(n):
            m = self.muestra_previa(rng)
            if all(m[k] == v for k, v in evidencia.items()):
                aceptadas += 1
                positivas += m[consulta]
        return (positivas / aceptadas if aceptadas else float("nan")), aceptadas


def red_del_retraso() -> RedBayesiana:
    return RedBayesiana([
        Nodo("Lluvia", (), {(): 0.20}),
        Nodo("Trafico", ("Lluvia",), {(True,): 0.70, (False,): 0.20}),
        Nodo("Averia", (), {(): 0.05}),
        Nodo("Retraso", ("Trafico", "Averia"), {
            (True, True): 0.95, (True, False): 0.60,
            (False, True): 0.90, (False, False): 0.05,
        }),
    ])


def leer_evidencia(texto: str) -> dict:
    """'Retraso=si,Lluvia=no' -> {'Retraso': True, 'Lluvia': False}."""
    e = {}
    for parte in filter(None, (p.strip() for p in texto.split(","))):
        k, v = parte.split("=")
        e[k.strip()] = v.strip().lower() in ("si", "sí", "s", "true", "1", "verdadero", "v")
    return e
