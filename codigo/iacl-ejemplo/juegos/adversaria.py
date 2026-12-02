"""Búsqueda adversaria (capítulo 06): minimax, poda alfa-beta y corte con función de evaluación.

Un juego se describe con una clase que tenga:
    inicial                 el estado de partida
    jugador(s)              a quién le toca ('MAX' o 'MIN', o el nombre que use el juego)
    acciones(s)             lista de jugadas legales
    resultado(s, a)         el estado después de la jugada
    es_terminal(s)          ¿terminó la partida?
    utilidad(s)             valor final desde el punto de vista de MAX (+1 gana, 0 empate, -1 pierde)
    es_max(s)               ¿le toca a MAX?

Referencia: Russell y Norvig, AIMA 4.ª ed., cap. 5 (MINIMAX-SEARCH y ALPHA-BETA-SEARCH).
"""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass
class Contador:
    nodos: int = 0      # estados visitados (incluida la raíz)
    hojas: int = 0      # estados terminales o cortados evaluados
    podas: int = 0      # veces que alfa-beta cortó las jugadas restantes de un nodo


def minimax(juego, estado, contador: Contador | None = None):
    """Devuelve (valor, mejor jugada) explorando el árbol completo."""
    c = contador if contador is not None else Contador()

    def valor(s):
        c.nodos += 1
        if juego.es_terminal(s):
            c.hojas += 1
            return juego.utilidad(s), None
        mejor_v, mejor_a = (-math.inf, None) if juego.es_max(s) else (math.inf, None)
        for a in juego.acciones(s):
            v, _ = valor(juego.resultado(s, a))
            if (juego.es_max(s) and v > mejor_v) or (not juego.es_max(s) and v < mejor_v):
                mejor_v, mejor_a = v, a
        return mejor_v, mejor_a

    return valor(estado)


def alfabeta(juego, estado, contador: Contador | None = None, profundidad: int | None = None,
             evaluar=None, ordenar=None):
    """Minimax con poda alfa-beta. Devuelve (valor, mejor jugada).

    alfa = lo mejor que MAX ya tiene asegurado en el camino; beta = lo mejor para MIN.
    Si un nodo ya no puede cambiar la decisión de arriba (alfa >= beta), se dejan de mirar sus
    jugadas restantes: se poda la rama. El valor de la raíz es el mismo que el de minimax.

    profundidad: si se da, corta la búsqueda a esa profundidad y usa evaluar(s) como estimación
                 (H-MINIMAX con prueba de corte).
    ordenar:     función (s, acciones) -> acciones en el orden en que conviene probarlas. Con buen
                 orden, alfa-beta mira del orden de b^(m/2) nodos en vez de b^m.
    """
    c = contador if contador is not None else Contador()

    def jugadas(s):
        a = juego.acciones(s)
        return ordenar(s, a) if ordenar else a

    def valor_max(s, alfa, beta, d):
        c.nodos += 1
        if juego.es_terminal(s):
            c.hojas += 1
            return juego.utilidad(s), None
        if profundidad is not None and d >= profundidad:
            c.hojas += 1
            return evaluar(s), None
        v, mejor = -math.inf, None
        for a in jugadas(s):
            v2, _ = valor_min(juego.resultado(s, a), alfa, beta, d + 1)
            if v2 > v:
                v, mejor = v2, a
                alfa = max(alfa, v)
            if v >= beta:
                c.podas += 1
                return v, mejor
        return v, mejor

    def valor_min(s, alfa, beta, d):
        c.nodos += 1
        if juego.es_terminal(s):
            c.hojas += 1
            return juego.utilidad(s), None
        if profundidad is not None and d >= profundidad:
            c.hojas += 1
            return evaluar(s), None
        v, mejor = math.inf, None
        for a in jugadas(s):
            v2, _ = valor_max(juego.resultado(s, a), alfa, beta, d + 1)
            if v2 < v:
                v, mejor = v2, a
                beta = min(beta, v)
            if v <= alfa:
                c.podas += 1
                return v, mejor
        return v, mejor

    if juego.es_max(estado):
        return valor_max(estado, -math.inf, math.inf, 0)
    return valor_min(estado, -math.inf, math.inf, 0)


# ---------------------------------------------------------------------------
# Árboles explícitos: para seguir a mano los ejemplos del capítulo
# ---------------------------------------------------------------------------
class ArbolDeJuego:
    """Un árbol escrito como listas anidadas; las hojas son números. La raíz es de MAX y los
    niveles alternan MAX, MIN, MAX... Las jugadas se numeran 0, 1, 2...

    Ejemplo clásico (AIMA, figura 5.2): [[3, 12, 8], [2, 4, 6], [14, 5, 2]] vale 3.
    """

    def __init__(self, arbol):
        self.inicial = (arbol, 0)           # (subárbol, profundidad)
        self.visitadas = []                 # hojas evaluadas, en orden (para ver qué se podó)

    def es_max(self, s):
        return s[1] % 2 == 0

    def acciones(self, s):
        return list(range(len(s[0])))

    def resultado(self, s, a):
        return (s[0][a], s[1] + 1)

    def es_terminal(self, s):
        return not isinstance(s[0], list)

    def utilidad(self, s):
        self.visitadas.append(s[0])
        return s[0]


def expectiminimax(nodo):
    """EXPECTIMINIMAX sobre un árbol explícito con nodos de azar.

    nodo = número (hoja) | ('max', [hijos]) | ('min', [hijos]) | ('azar', [(probabilidad, hijo), ...])
    Un nodo de azar vale el promedio de sus hijos pesado por la probabilidad de cada resultado.
    """
    if not isinstance(nodo, tuple):
        return nodo
    tipo, hijos = nodo
    if tipo == "max":
        return max(expectiminimax(h) for h in hijos)
    if tipo == "min":
        return min(expectiminimax(h) for h in hijos)
    if tipo == "azar":
        return sum(p * expectiminimax(h) for p, h in hijos)
    raise ValueError(f"tipo de nodo desconocido: {tipo}")
