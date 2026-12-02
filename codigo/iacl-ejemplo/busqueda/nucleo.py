"""Piezas comunes de todas las búsquedas: el problema, el nodo y el resultado con sus contadores.

Un problema de búsqueda se describe con cinco cosas (capítulo 02): estado inicial, acciones,
modelo de transición, prueba de meta y costo de cada paso. Aquí las dos del medio van juntas
en `sucesores(estado)`, que devuelve tuplas (acción, estado siguiente, costo del paso).
"""
from __future__ import annotations

from dataclasses import dataclass, field


class Problema:
    """Clase base. Cada problema concreto (ruta en la ciudad, 8-puzzle...) la hereda."""

    def __init__(self, inicial, meta=None):
        self.inicial = inicial
        self.meta = meta

    def es_meta(self, estado) -> bool:
        return estado == self.meta

    def sucesores(self, estado):
        """Devuelve una lista de (acción, estado siguiente, costo del paso)."""
        raise NotImplementedError

    def h(self, estado) -> float:
        """Heurística: costo estimado de estado a la meta. Por defecto 0 (sin información)."""
        return 0


@dataclass
class Nodo:
    """Un nodo del árbol de búsqueda: un estado más cómo se llegó a él."""
    estado: object
    padre: "Nodo | None" = None
    accion: object = None
    g: float = 0          # costo del camino desde el inicio
    profundidad: int = 0

    def camino(self):
        """Lista de nodos desde la raíz hasta este."""
        nodos, n = [], self
        while n is not None:
            nodos.append(n)
            n = n.padre
        return nodos[::-1]

    def en_camino(self, estado) -> bool:
        """¿El estado ya aparece entre los antecesores? (para evitar ciclos sin guardar explorados)."""
        n = self
        while n is not None:
            if n.estado == estado:
                return True
            n = n.padre
        return False


def expandir(problema: Problema, nodo: Nodo):
    """Genera los hijos de un nodo, en el orden en que el problema da los sucesores."""
    for accion, s2, costo in problema.sucesores(nodo.estado):
        yield Nodo(s2, nodo, accion, nodo.g + costo, nodo.profundidad + 1)


@dataclass
class Resultado:
    """Lo que devuelve cada algoritmo: la solución y cuánto trabajo y memoria le costó.

    expandidos   nodos sacados de la frontera a los que se les generaron los hijos
    generados    nodos creados (hijos), incluido el inicial
    max_frontera tamaño máximo que alcanzó la frontera
    memoria      máximo de nodos guardados a la vez: la tabla de alcanzados (que incluye a la
                 frontera); en profundidad, explorados más la pila; en las búsquedas en árbol
                 (profundidad limitada, IDA*), solo la pila o el camino actual
    orden        estados en el orden en que se expandieron (lo dibujan los laboratorios)
    notas        datos propios del algoritmo (por ejemplo, el último límite de la profundización)
    """
    algoritmo: str
    exito: bool = False
    camino: list = field(default_factory=list)     # estados, del inicio a la meta
    acciones: list = field(default_factory=list)
    costo: float = 0
    expandidos: int = 0
    generados: int = 1
    max_frontera: int = 1
    memoria: int = 1
    orden: list = field(default_factory=list)
    notas: dict = field(default_factory=dict)

    @property
    def pasos(self) -> int:
        return max(len(self.camino) - 1, 0)

    def con_solucion(self, nodo: Nodo | None) -> "Resultado":
        if nodo is not None:
            nodos = nodo.camino()
            self.exito = True
            self.camino = [n.estado for n in nodos]
            self.acciones = [n.accion for n in nodos[1:]]
            self.costo = nodo.g
        return self

    def resumen(self) -> str:
        if not self.exito:
            return f"{self.algoritmo:<25} sin solución   expandidos {self.expandidos:>8}"
        return (f"{self.algoritmo:<25} costo {self.costo:>4g}  pasos {self.pasos:>3}  "
                f"expandidos {self.expandidos:>8}  generados {self.generados:>8}  "
                f"memoria {self.memoria:>7}")
