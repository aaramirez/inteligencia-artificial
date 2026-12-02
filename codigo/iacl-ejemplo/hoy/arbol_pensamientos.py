"""El árbol de pensamientos con un proponente simulado (capítulo 14).

El árbol de pensamientos (Tree of Thoughts, Yao y otros, 2023) usa un modelo de lenguaje de dos
maneras: como PROPONENTE de pasos de razonamiento («pensamientos») y como EVALUADOR de los
estados parciales, y pone encima una búsqueda clásica (en anchura con haz, o en profundidad)
que conserva los mejores y descarta los que no llevan a nada.

Aquí no hay ningún modelo de lenguaje ni clave de API: el proponente y el evaluador son
simulados, con azar de semilla fija para que las cifras se repitan. El proponente, como un
modelo real, a veces se equivoca en la cuenta; un verificador aritmético lo detecta.

Tarea: el «juego del 24», la del artículo original. Con cuatro números y las cuatro operaciones
hay que llegar a 24 usando cada número una vez. Un pensamiento combina dos números en uno:
4 9 10 13 -> «13 - 9 = 4» -> quedan 4 4 10.
"""
from __future__ import annotations

import itertools
import random
from dataclasses import dataclass, field
from fractions import Fraction

OPERACIONES = ("+", "-", "*", "/")


@dataclass(frozen=True)
class Pensamiento:
    a: Fraction
    op: str
    b: Fraction
    resultado: Fraction           # lo que el proponente DICE que da (puede estar mal)

    def correcto(self) -> bool:
        return calcular(self.a, self.op, self.b) == self.resultado

    def __str__(self):
        return f"{fmt(self.a)} {self.op} {fmt(self.b)} = {fmt(self.resultado)}"


@dataclass(frozen=True)
class Estado:
    numeros: tuple                # números que quedan (Fraction), ordenados
    pasos: tuple = ()             # pensamientos que llevaron aquí

    def __str__(self):
        return " ".join(fmt(n) for n in self.numeros)


def fmt(x: Fraction) -> str:
    return str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"


def calcular(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    return a / b if b != 0 else None


def todos_los_pensamientos(numeros):
    """Todas las combinaciones de dos números con una operación (sin restas negativas ni /0)."""
    salida = []
    for i, j in itertools.permutations(range(len(numeros)), 2):
        a, b = numeros[i], numeros[j]
        for op in OPERACIONES:
            if op in "+*" and i > j:
                continue                 # conmutativas: una sola vez
            r = calcular(a, op, b)
            if r is None or r < 0:
                continue
            resto = [n for k, n in enumerate(numeros) if k not in (i, j)]
            salida.append((Pensamiento(a, op, b, r), resto))
    return salida


def aplicar(estado: Estado, p: Pensamiento) -> Estado:
    restantes = list(estado.numeros)
    restantes.remove(p.a)
    restantes.remove(p.b)
    return Estado(tuple(sorted(restantes + [p.resultado])), estado.pasos + (p,))


def resoluble(numeros) -> bool:
    """Búsqueda exhaustiva: ¿se puede llegar a 24? (la usa el evaluador simulado y el generador)."""
    if len(numeros) == 1:
        return numeros[0] == 24
    return any(resoluble(resto + [p.resultado]) for p, resto in todos_los_pensamientos(list(numeros)))


# ---------------------------------------------------------------------------
# El modelo simulado: proponente y evaluador
# ---------------------------------------------------------------------------
def sensatez(p: Pensamiento) -> float:
    """Cuánto «le gusta» al proponente simulado un pensamiento: como un modelo de lenguaje, prefiere
    cuentas que dan números enteros y, más todavía, divisores o múltiplos chicos de 24."""
    w = 1.0
    r = p.resultado
    if r.denominator == 1:
        w *= 3
        if r != 0 and (24 % r == 0 or (r % 24 == 0 and r <= 48)):
            w *= 3
    return w


class ModeloSimulado:
    """Imita a un modelo de lenguaje sin serlo.

    proponer(estado, k): elige al azar k pensamientos posibles, con preferencia por los «sensatos»
        (ver `sensatez`); con probabilidad `error` se equivoca en la cuenta (dice un resultado
        corrido en 1).
    evaluar(estado): 'seguro' (ya es 24), 'quizá' o 'imposible'. Mira un paso adelante y, con
        probabilidad `ruido`, se equivoca y dice 'quizá' o 'imposible' al revés.
    El azar depende del estado y de la semilla: el mismo estado recibe siempre la misma respuesta.
    """

    def __init__(self, semilla=0, error=0.15, ruido=0.1):
        self.semilla, self.error, self.ruido = semilla, error, ruido
        self.llamadas_proponer = 0
        self.llamadas_evaluar = 0

    def _rng(self, estado, que):
        return random.Random(f"{self.semilla}|{que}|{estado.numeros}|{len(estado.pasos)}")

    def proponer(self, estado: Estado, k: int = 5):
        self.llamadas_proponer += 1
        rng = self._rng(estado, "proponer")
        opciones = [p for p, _ in todos_los_pensamientos(list(estado.numeros))]
        elegidos = []
        pesos = [sensatez(p) for p in opciones]
        while opciones and len(elegidos) < k:            # muestreo pesado sin reposición
            i = rng.choices(range(len(opciones)), weights=pesos)[0]
            elegidos.append(opciones.pop(i))
            pesos.pop(i)
        salida = []
        for p in elegidos:
            if rng.random() < self.error:
                p = Pensamiento(p.a, p.op, p.b, p.resultado + 1)     # error de cuenta
            salida.append(p)
        return salida

    def evaluar(self, estado: Estado) -> str:
        self.llamadas_evaluar += 1
        nums = list(estado.numeros)
        if len(nums) == 1:
            return "seguro" if nums[0] == 24 else "imposible"
        verdad = "quizá" if resoluble(nums) else "imposible"
        if self._rng(estado, "evaluar").random() < self.ruido:
            return "imposible" if verdad == "quizá" else "quizá"
        return verdad


# ---------------------------------------------------------------------------
# Respuesta directa frente a búsqueda en el árbol de pensamientos
# ---------------------------------------------------------------------------
@dataclass
class Informe:
    metodo: str
    exito: bool = False
    pasos: tuple = ()
    propuestos: int = 0
    descartados_por_cuenta: int = 0      # el verificador encontró un error aritmético
    descartados_por_evaluador: int = 0   # el evaluador dijo 'imposible'
    descartados_por_haz: int = 0         # sobraron: no entraron entre los b mejores
    afirmo_exito: bool = False           # la respuesta DICE que llegó a 24 (aunque esté mal)
    niveles: list = field(default_factory=list)   # estados conservados en cada nivel


def respuesta_directa(numeros, modelo: ModeloSimulado) -> Informe:
    """Lo que hace un modelo que contesta de corrido (cadena de pensamiento): toma el primer
    pensamiento que se le ocurre en cada paso, sin evaluar ni volver atrás."""
    inf = Informe("respuesta directa")
    e = Estado(tuple(sorted(Fraction(n) for n in numeros)))
    while len(e.numeros) > 1:
        p = modelo.proponer(e, 1)[0]
        inf.propuestos += 1
        e = aplicar(e, p)
    inf.pasos = e.pasos
    inf.afirmo_exito = e.numeros[0] == 24
    inf.exito = inf.afirmo_exito and all(p.correcto() for p in e.pasos)
    return inf


def arbol_de_pensamientos(numeros, modelo: ModeloSimulado, propuestas: int = 8, haz: int = 5) -> Informe:
    """ToT con búsqueda en anchura (ToT-BFS): en cada nivel, cada estado del haz pide `propuestas`
    pensamientos; el verificador descarta los que tienen la cuenta mal; el evaluador califica los
    estados nuevos y se conservan los `haz` mejores ('seguro' antes que 'quizá'; 'imposible' se poda).
    """
    inf = Informe(f"árbol de pensamientos (b={haz})")
    frontera = [Estado(tuple(sorted(Fraction(n) for n in numeros)))]
    rango = {"seguro": 0, "quizá": 1}
    while frontera and len(frontera[0].numeros) > 1:
        candidatos = []
        for e in frontera:
            for p in modelo.proponer(e, propuestas):
                inf.propuestos += 1
                if not p.correcto():
                    inf.descartados_por_cuenta += 1
                    continue
                hijo = aplicar(e, p)
                valor = modelo.evaluar(hijo)
                if valor == "imposible":
                    inf.descartados_por_evaluador += 1
                    continue
                candidatos.append((rango[valor], len(candidatos), hijo))
        candidatos.sort(key=lambda x: (x[0], x[1]))
        inf.descartados_por_haz += max(0, len(candidatos) - haz)
        frontera = [h for _, _, h in candidatos[:haz]]
        inf.niveles.append([str(h) for h in frontera])
    ganadores = [e for e in frontera if len(e.numeros) == 1 and e.numeros[0] == 24]
    if ganadores:
        inf.exito = inf.afirmo_exito = True
        inf.pasos = ganadores[0].pasos
    return inf


def problemas(cuantos: int = 10, semilla: int = 0):
    """Instancias resolubles del juego del 24 con números del 1 al 13, elegidas con semilla fija."""
    rng = random.Random(semilla)
    todas = [c for c in itertools.combinations_with_replacement(range(1, 14), 4)]
    rng.shuffle(todas)
    salida = []
    for c in todas:
        if resoluble([Fraction(n) for n in c]):
            salida.append(c)
        if len(salida) == cuantos:
            break
    return salida
