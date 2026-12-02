"""Las estrategias de búsqueda del curso (capítulos 03 y 04), con contadores de trabajo y memoria.

Todas siguen la presentación de Russell y Norvig, «Artificial Intelligence: A Modern Approach»
(4.ª ed., cap. 3): la estrategia es solo el orden en que se saca algo de la frontera.

    anchura                 FIFO, prueba de meta al generar (temprana)
    profundidad             LIFO, búsqueda en grafo (no repite estados ya explorados)
    costo_uniforme          primero el menor g (Dijkstra), prueba de meta al sacar
    profundidad_limitada    LIFO en árbol, con límite y sin ciclos en el camino
    profundizacion_iterativa  repite la anterior con límites 0, 1, 2...
    bidireccional           costo uniforme desde el inicio y desde la meta a la vez
    voraz                   primero el menor h
    a_estrella              primero el menor f = g + peso·h
    ida_estrella            profundización iterativa sobre f (poca memoria)

Los empates en la cola de prioridad se rompen por orden de llegada (contador), para que las
cifras sean siempre las mismas.
"""
from __future__ import annotations

import heapq
import itertools
from collections import deque

from .nucleo import Nodo, Problema, Resultado, expandir


# ---------------------------------------------------------------------------
# Búsqueda primero el mejor: un solo esqueleto para costo uniforme, voraz y A*
# ---------------------------------------------------------------------------
def primero_el_mejor(problema: Problema, f, nombre: str) -> Resultado:
    """Esqueleto BEST-FIRST-SEARCH: frontera ordenada por f(nodo), tabla de alcanzados.

    Un estado se vuelve a meter en la frontera solo si se llega a él por un camino más barato.
    Las entradas viejas que quedan en la cola se descartan al sacarlas.
    """
    r = Resultado(nombre)
    contador = itertools.count()
    raiz = Nodo(problema.inicial)
    frontera = [(f(raiz), next(contador), raiz)]
    alcanzados = {problema.inicial: raiz}
    while frontera:
        _, _, nodo = heapq.heappop(frontera)
        if alcanzados[nodo.estado] is not nodo:      # entrada vieja: ya hay un camino mejor
            continue
        if problema.es_meta(nodo.estado):
            return r.con_solucion(nodo)
        r.expandidos += 1
        r.orden.append(nodo.estado)
        for hijo in expandir(problema, nodo):
            r.generados += 1
            s = hijo.estado
            if s not in alcanzados or hijo.g < alcanzados[s].g:
                alcanzados[s] = hijo
                heapq.heappush(frontera, (f(hijo), next(contador), hijo))
        r.max_frontera = max(r.max_frontera, len(frontera))
        r.memoria = max(r.memoria, len(alcanzados))
    return r


def costo_uniforme(problema: Problema) -> Resultado:
    return primero_el_mejor(problema, lambda n: n.g, "costo uniforme")


def voraz(problema: Problema) -> Resultado:
    return primero_el_mejor(problema, lambda n: problema.h(n.estado), "voraz")


def a_estrella(problema: Problema, peso: float = 1.0) -> Resultado:
    """A* con f = g + peso·h. Con peso 1 y h admisible devuelve el camino óptimo.

    peso 0 es costo uniforme; peso > 1 es «A* ponderado»: suele expandir menos, pero puede
    devolver un camino más caro (como mucho peso veces el óptimo si h es admisible).
    """
    nombre = "A*" if peso == 1 else f"A* (peso {peso:g})"
    return primero_el_mejor(problema, lambda n: n.g + peso * problema.h(n.estado), nombre)


# ---------------------------------------------------------------------------
# Búsquedas no informadas con frontera FIFO o LIFO
# ---------------------------------------------------------------------------
def anchura(problema: Problema) -> Resultado:
    """BREADTH-FIRST-SEARCH: la frontera es una cola; la meta se prueba al generar el hijo.

    Encuentra el camino con menos pasos (no necesariamente el más barato).
    """
    r = Resultado("anchura")
    raiz = Nodo(problema.inicial)
    if problema.es_meta(raiz.estado):
        return r.con_solucion(raiz)
    frontera = deque([raiz])
    alcanzados = {problema.inicial}
    while frontera:
        nodo = frontera.popleft()
        r.expandidos += 1
        r.orden.append(nodo.estado)
        for hijo in expandir(problema, nodo):
            r.generados += 1
            if problema.es_meta(hijo.estado):
                return r.con_solucion(hijo)
            if hijo.estado not in alcanzados:
                alcanzados.add(hijo.estado)
                frontera.append(hijo)
        r.max_frontera = max(r.max_frontera, len(frontera))
        r.memoria = max(r.memoria, len(alcanzados))
    return r


def profundidad(problema: Problema) -> Resultado:
    """Búsqueda en profundidad en grafo: la frontera es una pila y no se re-expande un estado.

    Los hijos se apilan al revés para que el primero (norte, en la ciudad) se pruebe primero.
    No es óptima: devuelve el primer camino que encuentra, a menudo largo y caro.
    """
    r = Resultado("profundidad")
    frontera = [Nodo(problema.inicial)]
    explorados = set()
    while frontera:
        nodo = frontera.pop()
        if nodo.estado in explorados:
            continue
        if problema.es_meta(nodo.estado):
            return r.con_solucion(nodo)
        explorados.add(nodo.estado)
        r.expandidos += 1
        r.orden.append(nodo.estado)
        hijos = [h for h in expandir(problema, nodo) if h.estado not in explorados]
        r.generados += len(hijos)
        frontera.extend(reversed(hijos))
        r.max_frontera = max(r.max_frontera, len(frontera))
        r.memoria = max(r.memoria, len(frontera) + len(explorados))
    return r


def profundidad_limitada(problema: Problema, limite: int, r: Resultado | None = None,
                         max_expandidos: int | None = None):
    """DEPTH-LIMITED-SEARCH en árbol: pila, sin tabla de explorados, solo evita ciclos en el camino.

    Devuelve (resultado, se_corto). se_corto=True significa que hubo nodos en el límite: con un
    límite mayor podría haber solución. La memoria es solo la pila (crece con b·d, no con b^d).
    max_expandidos: tope de trabajo; si se alcanza, se abandona y queda notas["cortado"] = True.
    """
    r = r or Resultado(f"profundidad limitada ({limite})")
    frontera = [Nodo(problema.inicial)]
    se_corto = False
    while frontera:
        nodo = frontera.pop()
        if problema.es_meta(nodo.estado):
            r.con_solucion(nodo)
            return r, False
        if nodo.profundidad >= limite:
            se_corto = True
            continue
        if max_expandidos is not None and r.expandidos >= max_expandidos:
            r.notas["cortado"] = True
            return r, False
        r.expandidos += 1
        r.orden.append(nodo.estado)
        hijos = [h for h in expandir(problema, nodo) if not nodo.en_camino(h.estado)]
        r.generados += len(hijos)
        frontera.extend(reversed(hijos))
        r.max_frontera = max(r.max_frontera, len(frontera))
        r.memoria = max(r.memoria, len(frontera))
    return r, se_corto


def profundizacion_iterativa(problema: Problema, limite_maximo: int = 200,
                             max_expandidos: int | None = None) -> Resultado:
    """ITERATIVE-DEEPENING-SEARCH: profundidad limitada con límites 0, 1, 2... hasta hallar la meta.

    Los contadores suman el trabajo de todas las iteraciones (se repiten los niveles de arriba).
    max_expandidos: tope de trabajo total (en mapas grandes la búsqueda en árbol explota).
    """
    r = Resultado("profundización iterativa")
    for limite in range(limite_maximo + 1):
        r.orden = []                     # el orden que se dibuja es el de la última iteración
        r, se_corto = profundidad_limitada(problema, limite, r, max_expandidos)
        r.notas["limite"] = limite
        if r.exito or not se_corto:
            return r
    return r


def bidireccional(problema: Problema) -> Resultado:
    """Costo uniforme desde el inicio y desde la meta a la vez (BIBF-SEARCH con f = g).

    Necesita acciones reversibles (en la ciudad las calles son de doble sentido) y una meta única.
    Se detiene cuando el mejor encuentro conocido no puede mejorarse: el menor g de una frontera
    más el menor g de la otra ya es mayor o igual que el costo de ese encuentro.
    """
    r = Resultado("bidireccional")
    contador = itertools.count()
    inicio, meta = Nodo(problema.inicial), Nodo(problema.meta)
    if problema.es_meta(inicio.estado):
        return r.con_solucion(inicio)
    lados = {
        "ida": {"frontera": [(0, next(contador), inicio)], "alcanzados": {inicio.estado: inicio}},
        "vuelta": {"frontera": [(0, next(contador), meta)], "alcanzados": {meta.estado: meta}},
    }
    mejor = None   # (costo, nodo de ida, nodo de vuelta)

    def limpiar(lado):
        fr, alc = lado["frontera"], lado["alcanzados"]
        while fr and alc[fr[0][2].estado] is not fr[0][2]:
            heapq.heappop(fr)

    while True:
        for lado in lados.values():
            limpiar(lado)
        fi, fv = lados["ida"]["frontera"], lados["vuelta"]["frontera"]
        if not fi or not fv:
            break
        if mejor and fi[0][0] + fv[0][0] >= mejor[0]:
            break
        # Se avanza por el lado cuya frontera tiene el menor g.
        nombre = "ida" if fi[0][0] <= fv[0][0] else "vuelta"
        lado, otro = lados[nombre], lados["vuelta" if nombre == "ida" else "ida"]
        _, _, nodo = heapq.heappop(lado["frontera"])
        r.expandidos += 1
        r.orden.append(nodo.estado)
        for hijo in expandir(problema, nodo):
            r.generados += 1
            s = hijo.estado
            alc = lado["alcanzados"]
            if s not in alc or hijo.g < alc[s].g:
                alc[s] = hijo
                heapq.heappush(lado["frontera"], (hijo.g, next(contador), hijo))
                if s in otro["alcanzados"]:
                    total = hijo.g + otro["alcanzados"][s].g
                    if mejor is None or total < mejor[0]:
                        par = (hijo, otro["alcanzados"][s])
                        mejor = (total,) + (par if nombre == "ida" else par[::-1])
        tam = len(fi) + len(fv)
        r.max_frontera = max(r.max_frontera, tam)
        r.memoria = max(r.memoria, len(lados["ida"]["alcanzados"]) + len(lados["vuelta"]["alcanzados"]))
    if mejor is None:
        return r
    # Unir los dos medios caminos: el de ida tal cual y el de vuelta al revés.
    _, ida, vuelta = mejor
    estados = [n.estado for n in ida.camino()]
    n = vuelta.padre
    while n is not None:
        estados.append(n.estado)
        n = n.padre
    r.exito = True
    r.camino = estados
    r.costo = mejor[0]
    r.acciones = [None] * (len(estados) - 1)
    return r


def ida_estrella(problema: Problema) -> Resultado:
    """IDA*: profundización iterativa con un límite sobre f = g + h en vez de la profundidad.

    Cada iteración es una búsqueda en profundidad que corta las ramas con f > límite; el
    siguiente límite es el menor f que se cortó. Usa memoria lineal en la profundidad.
    """
    r = Resultado("IDA*")
    raiz = Nodo(problema.inicial)
    limite = problema.h(raiz.estado)
    infinito = float("inf")

    def contorno(nodo, limite):
        """Devuelve (nodo meta o None, menor f que superó el límite)."""
        f = nodo.g + problema.h(nodo.estado)
        if f > limite:
            return None, f
        if problema.es_meta(nodo.estado):
            return nodo, f
        r.expandidos += 1
        r.orden.append(nodo.estado)
        r.memoria = max(r.memoria, nodo.profundidad + 1)
        siguiente = infinito
        for hijo in expandir(problema, nodo):
            if nodo.en_camino(hijo.estado):
                continue
            r.generados += 1
            hallado, f_corte = contorno(hijo, limite)
            if hallado is not None:
                return hallado, f_corte
            siguiente = min(siguiente, f_corte)
        return None, siguiente

    while True:
        r.orden = []
        hallado, nuevo = contorno(raiz, limite)
        if hallado is not None:
            return r.con_solucion(hallado)
        if nuevo == infinito:
            return r
        limite = nuevo


ALGORITMOS = {
    "anchura": anchura,
    "profundidad": profundidad,
    "costo_uniforme": costo_uniforme,
    "profundizacion_iterativa": profundizacion_iterativa,
    "bidireccional": bidireccional,
    "voraz": voraz,
    "a_estrella": a_estrella,
    "ida_estrella": ida_estrella,
}
