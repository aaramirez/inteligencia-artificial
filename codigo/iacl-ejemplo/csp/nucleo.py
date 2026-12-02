"""Problemas de satisfacción de restricciones (capítulo 07).

Un CSP tiene variables, un dominio de valores para cada una y restricciones binarias entre pares
de variables vecinas. Aquí la restricción es una función restriccion(A, a, B, b) que dice si
A = a y B = b son compatibles.

Algoritmos (Russell y Norvig, AIMA 4.ª ed., cap. 6):
    ac3                 consistencia de arcos (Mackworth, 1977)
    vuelta_atras        BACKTRACKING-SEARCH con:
                          seleccion = 'primera' | 'mrv'            (variable más restringida)
                          orden     = 'dominio' | 'lcv'            (valor menos restrictivo)
                          inferencia = 'ninguna' | 'adelante' | 'mac'
                              adelante = verificación hacia adelante (forward checking)
                              mac = mantener consistencia de arcos (AC-3 tras cada asignación)
    min_conflictos      búsqueda local para CSP
"""
from __future__ import annotations

import random
from collections import deque
from dataclasses import dataclass, field


class CSP:
    def __init__(self, variables, dominios, vecinos, restriccion, nombre="CSP"):
        self.variables = list(variables)
        self.dominios = {v: list(dominios[v]) for v in self.variables}
        self.vecinos = {v: list(vecinos.get(v, [])) for v in self.variables}
        self.restriccion = restriccion
        self.nombre = nombre

    def conflictos(self, var, valor, asignacion) -> int:
        """Cuántas restricciones violaría var = valor con la asignación actual."""
        return sum(1 for w in self.vecinos[var]
                   if w in asignacion and not self.restriccion(var, valor, w, asignacion[w]))

    def es_solucion(self, asignacion) -> bool:
        return (len(asignacion) == len(self.variables)
                and all(self.conflictos(v, asignacion[v], asignacion) == 0 for v in self.variables))


@dataclass
class Estadisticas:
    asignaciones: int = 0     # veces que se le dio un valor a una variable
    retrocesos: int = 0       # veces que un valor falló y hubo que deshacerlo
    revisiones: int = 0       # arcos revisados por AC-3
    podados: int = 0          # valores tachados de los dominios por la inferencia
    pasos: int = 0            # pasos de mínimos conflictos
    traza: list = field(default_factory=list)   # (evento, variable, valor) para los laboratorios


# ---------------------------------------------------------------------------
# AC-3
# ---------------------------------------------------------------------------
def revisar(csp: CSP, dominios, xi, xj, est: Estadisticas) -> bool:
    """Quita de dom(xi) los valores que no tienen ningún valor compatible en dom(xj)."""
    revisado = False
    for x in list(dominios[xi]):
        if not any(csp.restriccion(xi, x, xj, y) for y in dominios[xj]):
            dominios[xi].remove(x)
            est.podados += 1
            est.traza.append(("tacha", xi, x))
            revisado = True
    return revisado


def ac3(csp: CSP, dominios=None, arcos=None, est: Estadisticas | None = None):
    """AC-3. Devuelve (consistente, dominios reducidos). No cambia csp.dominios.

    arcos: cola inicial de arcos (xi, xj); por defecto, todos los del problema.
    """
    est = est if est is not None else Estadisticas()
    dominios = {v: list(d) for v, d in (dominios or csp.dominios).items()}
    cola = deque(arcos if arcos is not None else [(xi, xj) for xi in csp.variables for xj in csp.vecinos[xi]])
    while cola:
        xi, xj = cola.popleft()
        est.revisiones += 1
        if revisar(csp, dominios, xi, xj, est):
            if not dominios[xi]:
                return False, dominios
            for xk in csp.vecinos[xi]:
                if xk != xj:
                    cola.append((xk, xi))
    return True, dominios


# ---------------------------------------------------------------------------
# Vuelta atrás
# ---------------------------------------------------------------------------
def vuelta_atras(csp: CSP, seleccion="primera", orden="dominio", inferencia="ninguna",
                 dominios=None, max_asignaciones: int = 10_000_000):
    """Búsqueda con vuelta atrás. Devuelve (asignación o None, Estadisticas)."""
    est = Estadisticas()
    doms = {v: list(d) for v, d in (dominios or csp.dominios).items()}

    def elegir_variable(asig, doms):
        libres = [v for v in csp.variables if v not in asig]
        if seleccion == "mrv":
            # Menos valores legales primero; empate: la que tiene más vecinos sin asignar (grado).
            def legales(v):
                return sum(1 for x in doms[v] if csp.conflictos(v, x, asig) == 0)
            return min(libres, key=lambda v: (legales(v), -sum(1 for w in csp.vecinos[v] if w not in asig)))
        return libres[0]

    def ordenar_valores(var, asig, doms):
        if orden == "lcv":
            # Primero el valor que deja más opciones a los vecinos sin asignar.
            def descarta(x):
                return sum(1 for w in csp.vecinos[var] if w not in asig
                           for y in doms[w] if not csp.restriccion(var, x, w, y))
            return sorted(doms[var], key=descarta)
        return list(doms[var])

    def inferir(var, valor, asig, doms):
        """Devuelve los dominios reducidos, o None si algún dominio quedó vacío."""
        nuevos = {v: list(d) for v, d in doms.items()}
        nuevos[var] = [valor]
        if inferencia == "adelante":
            for w in csp.vecinos[var]:
                if w not in asig:
                    antes = len(nuevos[w])
                    nuevos[w] = [y for y in nuevos[w] if csp.restriccion(var, valor, w, y)]
                    est.podados += antes - len(nuevos[w])
                    if not nuevos[w]:
                        return None
        elif inferencia == "mac":
            ok, nuevos = ac3(csp, nuevos, [(w, var) for w in csp.vecinos[var] if w not in asig], est)
            if not ok:
                return None
        return nuevos

    def buscar(asig, doms):
        if len(asig) == len(csp.variables):
            return dict(asig)
        if est.asignaciones >= max_asignaciones:
            return None
        var = elegir_variable(asig, doms)
        for valor in ordenar_valores(var, asig, doms):
            if csp.conflictos(var, valor, asig) == 0:
                asig[var] = valor
                est.asignaciones += 1
                est.traza.append(("asigna", var, valor))
                nuevos = inferir(var, valor, asig, doms)
                if nuevos is not None:
                    r = buscar(asig, nuevos)
                    if r is not None:
                        return r
                del asig[var]
                est.retrocesos += 1
                est.traza.append(("retrocede", var, valor))
        return None

    return buscar({}, doms), est


# ---------------------------------------------------------------------------
# Mínimos conflictos
# ---------------------------------------------------------------------------
def min_conflictos(csp: CSP, semilla: int = 0, max_pasos: int = 100_000):
    """MIN-CONFLICTS: parte de una asignación completa al azar y, en cada paso, toma una variable en
    conflicto al azar y le da el valor que menos conflictos produce (empates al azar).
    Devuelve (asignación o None, Estadisticas).
    """
    rng = random.Random(semilla)
    est = Estadisticas()
    asig = {v: rng.choice(csp.dominios[v]) for v in csp.variables}
    for paso in range(max_pasos):
        en_conflicto = [v for v in csp.variables if csp.conflictos(v, asig[v], asig) > 0]
        if not en_conflicto:
            est.pasos = paso
            return asig, est
        var = rng.choice(en_conflicto)
        cuenta = {x: csp.conflictos(var, x, asig) for x in csp.dominios[var]}
        minimo = min(cuenta.values())
        asig[var] = rng.choice([x for x, c in cuenta.items() if c == minimo])
        est.asignaciones += 1
    est.pasos = max_pasos
    return None, est
