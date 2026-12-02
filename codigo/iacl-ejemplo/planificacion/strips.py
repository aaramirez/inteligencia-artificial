"""Planificación clásica con acciones STRIPS (capítulo 13).

Un estado es un conjunto de átomos verdaderos (hipótesis del mundo cerrado: lo que no está es
falso). Una acción tiene precondiciones, una lista de agregar y una lista de borrar:

    aplicable(s)  si  pre ⊆ s
    resultado(s)  =   (s − borrar) ∪ agregar

Planificar hacia adelante es buscar en el espacio de estados (se reutilizan las búsquedas del
capítulo 03-04). Planificar hacia atrás es buscar en el espacio de METAS por regresión:
una acción es relevante para la meta g si agrega algo de g y no borra nada de g, y entonces

    regresión(g, a) = (g − agregar) ∪ pre

y se termina cuando la meta regresada ya es verdadera en el estado inicial.

El formato de texto («PDDL simplificado») para escribir dominios está en `leer_dominio`.
Referencia: Fikes y Nilsson (1971); Russell y Norvig, AIMA 4.ª ed., cap. 11.
"""
from __future__ import annotations

import itertools
import re
from dataclasses import dataclass

from busqueda.algoritmos import a_estrella, anchura
from busqueda.nucleo import Problema, Resultado


@dataclass(frozen=True)
class Accion:
    nombre: str
    pre: frozenset
    agregar: frozenset
    borrar: frozenset
    costo: float = 1

    def aplicable(self, estado) -> bool:
        return self.pre <= estado

    def aplicar(self, estado) -> frozenset:
        return (estado - self.borrar) | self.agregar

    def __str__(self):
        return self.nombre


@dataclass
class ProblemaSTRIPS:
    inicial: frozenset
    metas: frozenset
    acciones: list

    def es_meta(self, estado) -> bool:
        return self.metas <= estado


# ---------------------------------------------------------------------------
# Heurísticas independientes del dominio
# ---------------------------------------------------------------------------
def h_metas(problema: ProblemaSTRIPS):
    """Cuántas metas faltan. Rápida; es admisible si ninguna acción logra dos metas a la vez y
    todas cuestan al menos 1 (pasa en los dominios de este curso)."""
    return lambda s: len(problema.metas - s)


def h_relajada(problema: ProblemaSTRIPS, combinar=max):
    """Heurísticas del problema relajado sin listas de borrar (Bonet y Geffner, 2001).

    Se calcula el costo de lograr cada átomo si las acciones nunca borraran nada:
    combinar=max da h_max (admisible); combinar=sum da h_add (más informada, no admisible).
    """
    acciones = problema.acciones

    def h(s):
        costo = {p: 0 for p in s}
        cambio = True
        while cambio:
            cambio = False
            for a in acciones:
                if all(p in costo for p in a.pre):
                    c_pre = combinar([costo[p] for p in a.pre]) if a.pre else 0
                    for q in a.agregar:
                        nuevo = c_pre + a.costo
                        if nuevo < costo.get(q, float("inf")):
                            costo[q] = nuevo
                            cambio = True
        if any(m not in costo for m in problema.metas):
            return float("inf")
        valores = [costo[m] for m in problema.metas]
        return combinar(valores) if valores else 0

    return h


# ---------------------------------------------------------------------------
# Hacia adelante y hacia atrás, reutilizando las búsquedas del capítulo 03-04
# ---------------------------------------------------------------------------
class _Adelante(Problema):
    def __init__(self, p: ProblemaSTRIPS, h=None):
        super().__init__(p.inicial)
        self.p, self._h = p, h

    def es_meta(self, s):
        return self.p.es_meta(s)

    def sucesores(self, s):
        return [(a, a.aplicar(s), a.costo) for a in self.p.acciones if a.aplicable(s)]

    def h(self, s):
        return self._h(s) if self._h else 0


class _Atras(Problema):
    def __init__(self, p: ProblemaSTRIPS):
        super().__init__(p.metas)
        self.p = p

    def es_meta(self, g):
        return g <= self.p.inicial

    def sucesores(self, g):
        salida = []
        for a in self.p.acciones:
            if a.agregar & g and not (a.borrar & g):
                salida.append((a, (g - a.agregar) | a.pre, a.costo))
        return salida


def planificar_adelante(p: ProblemaSTRIPS, heuristica=None, algoritmo="a_estrella") -> Resultado:
    """Devuelve el Resultado de la búsqueda; .acciones es el plan.

    algoritmo: 'anchura' (menos acciones) o 'a_estrella' (menor costo; con heuristica=None es costo uniforme).
    """
    problema = _Adelante(p, heuristica)
    r = anchura(problema) if algoritmo == "anchura" else a_estrella(problema)
    r.algoritmo = f"adelante ({algoritmo})"
    return r


def planificar_atras(p: ProblemaSTRIPS) -> Resultado:
    """Regresión con búsqueda en anchura. El plan sale al revés: se invierte al final."""
    r = anchura(_Atras(p))
    r.algoritmo = "atrás (regresión, anchura)"
    r.acciones = list(reversed(r.acciones))
    return r


def ejecutar(p: ProblemaSTRIPS, plan, estado=None):
    """Simula el plan desde el estado inicial. Devuelve (estado final, índice del primer paso
    inválido o None, precondiciones que faltaban en ese paso)."""
    s = p.inicial if estado is None else estado
    for i, a in enumerate(plan):
        if not a.aplicable(s):
            return s, i, a.pre - s
        s = a.aplicar(s)
    return s, None, frozenset()


# ---------------------------------------------------------------------------
# PDDL simplificado
# ---------------------------------------------------------------------------
def _atomos(texto: str) -> list:
    """'Sobre(A, B), -Libre(?y)' -> ['Sobre(A,B)', '-Libre(?y)'] (sin espacios)."""
    texto = texto.replace(" ", "")
    return [t for t in re.findall(r"-?\w+\([^)]*\)|-?\w+", texto) if t]


def _sustituir(atomo: str, ligado: dict) -> str:
    return re.sub(r"\?\w+", lambda m: ligado[m.group(0)], atomo)


def leer_dominio(texto: str) -> ProblemaSTRIPS:
    """Lee un dominio y un problema en PDDL simplificado y lo «aterriza» (genera las acciones concretas).

    OBJETOS tipo: o1 o2 o3          (un objeto puede tener varios tipos)
    ACCION Nombre(?x:tipo, ?y:tipo)
      PRE  P(?x), Q(?x, ?y)
      EFECTO R(?y), -P(?x)          (con - se borra)
      COSTO 1                       (opcional)
    INICIO P(o1), ...
    META   R(o2), ...

    Los parámetros de una acción toman siempre objetos distintos entre sí.
    """
    objetos, esquemas, inicio, meta = {}, [], [], []
    actual = None
    for linea in texto.splitlines():
        linea = linea.split("#")[0].strip()
        if not linea:
            continue
        clave, _, resto = linea.partition(" ")
        if clave == "OBJETOS":
            tipo, _, nombres = resto.partition(":")
            objetos.setdefault(tipo.strip(), []).extend(nombres.split())
        elif clave == "ACCION":
            m = re.match(r"(\w+)\((.*)\)", resto.replace(" ", ""))
            params = [p.split(":") for p in m.group(2).split(",")] if m.group(2) else []
            actual = {"nombre": m.group(1), "params": params, "pre": [], "efecto": [], "costo": 1}
            esquemas.append(actual)
        elif clave == "PRE":
            actual["pre"] = _atomos(resto)
        elif clave == "EFECTO":
            actual["efecto"] = _atomos(resto)
        elif clave == "COSTO":
            actual["costo"] = float(resto)
        elif clave == "INICIO":
            inicio = _atomos(resto)
        elif clave == "META":
            meta = _atomos(resto)
        else:
            raise ValueError(f"no entiendo la línea «{linea}»")
    acciones = []
    for e in esquemas:
        dominios = [objetos[tipo] for _, tipo in e["params"]]
        for valores in itertools.product(*dominios):
            if len(set(valores)) < len(valores):
                continue
            ligado = {nombre: v for (nombre, _), v in zip(e["params"], valores)}
            pre = frozenset(_sustituir(a, ligado) for a in e["pre"])
            agregar = frozenset(_sustituir(a, ligado) for a in e["efecto"] if not a.startswith("-"))
            borrar = frozenset(_sustituir(a[1:], ligado) for a in e["efecto"] if a.startswith("-"))
            acciones.append(Accion(f"{e['nombre']}({','.join(valores)})", pre, agregar, borrar, e["costo"]))
    return ProblemaSTRIPS(frozenset(inicio), frozenset(meta), acciones)
