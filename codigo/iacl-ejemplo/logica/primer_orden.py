"""Lógica de primer orden con cláusulas definidas (capítulo 09): unificación y encadenamiento.

Notación (la misma del archivo ciudad.kb):
    variables      empiezan con ?            ?x  ?paquete
    constantes     empiezan con mayúscula    Deposito  A  P1
    átomos         Predicado(t1, t2, ...)    Destino(P1, C)
    hechos         Destino(P1, C).
    reglas         Paquete(?p) & Destino(?p, ?d) => Entregable(?p).

Internamente un átomo o término compuesto es una tupla ('Destino', 'P1', 'C').
Referencia: Russell y Norvig, AIMA 4.ª ed., cap. 9 (UNIFY, FOL-FC-ASK, FOL-BC-ASK).
"""
from __future__ import annotations

import itertools
import re
from dataclasses import dataclass, field
from pathlib import Path


def es_variable(t) -> bool:
    return isinstance(t, str) and t.startswith("?")


# ---------------------------------------------------------------------------
# Lectura
# ---------------------------------------------------------------------------
_TOK = re.compile(r"\s*(\?[A-Za-z_][A-Za-z0-9_]*|[A-Za-z_][A-Za-z0-9_]*|[(),])")


def leer_termino(texto: str):
    """'Destino(P1, ?d)' -> ('Destino', 'P1', '?d'). Acepta términos anidados: Madre(Padre(?x))."""
    tokens = _TOK.findall(texto)
    if "".join(tokens).replace(" ", "") != re.sub(r"\s", "", texto):
        raise ValueError(f"no entiendo «{texto}»")
    i = 0

    def termino():
        nonlocal i
        nombre = tokens[i]
        i += 1
        if i < len(tokens) and tokens[i] == "(":
            i += 1
            args = [termino()]
            while tokens[i] == ",":
                i += 1
                args.append(termino())
            if tokens[i] != ")":
                raise ValueError(f"falta ')' en «{texto}»")
            i += 1
            return (nombre, *args)
        return nombre

    t = termino()
    if i != len(tokens):
        raise ValueError(f"sobra texto en «{texto}»")
    return t


def escribir(t) -> str:
    if isinstance(t, tuple):
        return f"{t[0]}({', '.join(escribir(a) for a in t[1:])})"
    return str(t)


def _partir_conjuncion(texto):
    """Separa por & los átomos de nivel superior (no dentro de paréntesis)."""
    partes, nivel, actual = [], 0, ""
    for ch in texto:
        if ch == "(":
            nivel += 1
        elif ch == ")":
            nivel -= 1
        if ch == "&" and nivel == 0:
            partes.append(actual)
            actual = ""
        else:
            actual += ch
    partes.append(actual)
    return [leer_termino(p.strip()) for p in partes if p.strip()]


@dataclass
class Clausula:
    premisas: list
    conclusion: tuple

    def __str__(self):
        if not self.premisas:
            return escribir(self.conclusion)
        return " & ".join(escribir(p) for p in self.premisas) + " => " + escribir(self.conclusion)


def leer_clausula(linea: str) -> Clausula:
    linea = linea.strip().rstrip(".")
    if "=>" in linea:
        izq, der = linea.split("=>")
        return Clausula(_partir_conjuncion(izq), leer_termino(der.strip()))
    return Clausula([], leer_termino(linea))


# ---------------------------------------------------------------------------
# Unificación
# ---------------------------------------------------------------------------
def sustituir(t, theta: dict):
    """Aplica la sustitución theta (dict variable -> término) a t, siguiendo cadenas ?x -> ?y -> A."""
    if es_variable(t):
        return sustituir(theta[t], theta) if t in theta else t
    if isinstance(t, tuple):
        return tuple(sustituir(a, theta) for a in t)
    return t


def aparece(var, t, theta) -> bool:
    """Prueba de ocurrencia: ¿var aparece dentro de t? (evita ?x = F(?x))."""
    if var == t:
        return True
    if es_variable(t) and t in theta:
        return aparece(var, theta[t], theta)
    if isinstance(t, tuple):
        return any(aparece(var, a, theta) for a in t)
    return False


def unificar(x, y, theta: dict | None = None, traza: list | None = None):
    """UNIFY: devuelve la sustitución más general que hace iguales a x e y, o None si no existe.

    traza (opcional) recibe un texto por paso, para ver dónde falla.
    """
    if theta is None:
        theta = {}
    if traza is not None:
        traza.append(f"unificar {escribir(x)} con {escribir(y)}")
    if x == y:
        return theta
    if es_variable(x):
        return _unificar_var(x, y, theta, traza)
    if es_variable(y):
        return _unificar_var(y, x, theta, traza)
    if isinstance(x, tuple) and isinstance(y, tuple):
        if len(x) != len(y) or x[0] != y[0]:
            if traza is not None:
                traza.append(f"  falla: {x[0]}/{len(x) - 1} no es {y[0]}/{len(y) - 1}")
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unificar(a, b, theta, traza)
            if theta is None:
                return None
        return theta
    if traza is not None:
        traza.append(f"  falla: {escribir(x)} y {escribir(y)} son constantes distintas")
    return None


def mgu(x, y, traza: list | None = None):
    """Unificador más general ya resuelto: cada variable apunta a su valor final.

    unificar() devuelve las ligaduras tal como se fueron haciendo (?x := Madre(?y), ?y := Juan);
    mgu() las compone: {?x: Madre(Juan), ?y: Juan}. None si no unifican.
    """
    x = leer_termino(x) if isinstance(x, str) else x
    y = leer_termino(y) if isinstance(y, str) else y
    theta = unificar(x, y, {}, traza)
    if theta is None:
        return None
    return {v: sustituir(v, theta) for v in sorted(theta)}


def _unificar_var(var, t, theta, traza):
    if var in theta:
        return unificar(theta[var], t, theta, traza)
    if es_variable(t) and t in theta:
        return unificar(var, theta[t], theta, traza)
    if aparece(var, t, theta):
        if traza is not None:
            traza.append(f"  falla la prueba de ocurrencia: {var} aparece en {escribir(t)}")
        return None
    if traza is not None:
        traza.append(f"  {var} := {escribir(t)}")
    return {**theta, var: t}


def variables_de(t) -> set:
    if es_variable(t):
        return {t}
    if isinstance(t, tuple):
        return set().union(*(variables_de(a) for a in t[1:])) if len(t) > 1 else set()
    return set()


def variante(t):
    """Forma canónica de un átomo: renombra sus variables ?0, ?1... en orden de aparición.
    Dos metas que solo difieren en los nombres de sus variables tienen la misma forma."""
    nombres = {}

    def r(x):
        if es_variable(x):
            return nombres.setdefault(x, f"?{len(nombres)}")
        if isinstance(x, tuple):
            return tuple(r(a) for a in x)
        return x
    return r(t)


_contador = itertools.count(1)


def estandarizar(c: Clausula) -> Clausula:
    """Renombra las variables de la cláusula para que no choquen con las de otra (?x -> ?x_7)."""
    n = next(_contador)
    vs = set().union(variables_de(c.conclusion), *(variables_de(p) for p in c.premisas))
    theta = {v: f"{v}_{n}" for v in vs}
    return Clausula([sustituir(p, theta) for p in c.premisas], sustituir(c.conclusion, theta))


# ---------------------------------------------------------------------------
# Base de conocimiento de primer orden
# ---------------------------------------------------------------------------
@dataclass
class ResultadoFC:
    hechos: set
    nuevos: list = field(default_factory=list)   # (hecho, regla que lo produjo, ronda)
    rondas: int = 0


class BaseDePrimerOrden:
    def __init__(self, lineas=()):
        self.clausulas: list[Clausula] = []
        for l in lineas:
            self.decir(l)

    @classmethod
    def desde_archivo(cls, ruta) -> "BaseDePrimerOrden":
        lineas = []
        for l in Path(ruta).read_text(encoding="utf-8").splitlines():
            l = l.split("#")[0].strip()
            if l:
                lineas.append(l)
        return cls(lineas)

    def decir(self, linea):
        self.clausulas.append(leer_clausula(linea) if isinstance(linea, str) else linea)

    @property
    def hechos(self):
        return {c.conclusion for c in self.clausulas if not c.premisas}

    @property
    def reglas(self):
        return [c for c in self.clausulas if c.premisas]

    def adelante(self, max_rondas: int = 100) -> ResultadoFC:
        """FOL-FC-ASK sin consulta: aplica todas las reglas a los hechos conocidos, por rondas, hasta
        que ninguna regla produce un hecho nuevo (punto fijo). Devuelve todos los hechos deducidos.
        """
        conocidos = set(self.hechos)
        r = ResultadoFC(conocidos)
        for ronda in range(1, max_rondas + 1):
            nuevos = []
            lista = sorted(conocidos, key=escribir)
            for regla in self.reglas:
                for theta in self._emparejar(regla.premisas, {}, lista):
                    hecho = sustituir(regla.conclusion, theta)
                    if hecho not in conocidos and hecho not in [h for h, _ in nuevos]:
                        nuevos.append((hecho, regla))
            if not nuevos:
                break
            for hecho, regla in nuevos:
                conocidos.add(hecho)
                r.nuevos.append((hecho, regla, ronda))
            r.rondas = ronda
        return r

    def _emparejar(self, premisas, theta, hechos):
        """Todas las sustituciones que hacen verdaderas a todas las premisas con los hechos dados."""
        if not premisas:
            yield theta
            return
        primera = sustituir(premisas[0], theta)
        for h in hechos:
            t2 = unificar(primera, h, dict(theta))
            if t2 is not None:
                yield from self._emparejar(premisas[1:], t2, hechos)

    def atras(self, consulta, profundidad_max: int = 30):
        """FOL-BC-ASK: genera cada sustitución que prueba la consulta (con las variables de la consulta)."""
        consulta = leer_termino(consulta) if isinstance(consulta, str) else consulta
        vistas = set()
        for theta in self._probar([consulta], {}, 0, profundidad_max, ()):
            respuesta = {v: sustituir(v, theta) for v in sorted(variables_de(consulta))}
            clave = tuple(sorted(respuesta.items()))
            if clave not in vistas:
                vistas.add(clave)
                yield respuesta

    def _probar(self, metas, theta, nivel, maximo, pila):
        if not metas:
            yield theta
            return
        if nivel > maximo:
            return
        meta = sustituir(metas[0], theta)
        forma = variante(meta)
        if forma in pila:         # la misma meta (salvo nombres de variables) ya está en esta rama: ciclo
            return
        for c in self.clausulas:
            c2 = estandarizar(c)
            t2 = unificar(c2.conclusion, meta, dict(theta))
            if t2 is not None:
                for t3 in self._probar(c2.premisas, t2, nivel + 1, maximo, pila + (forma,)):
                    yield from self._probar(metas[1:], t3, nivel, maximo, pila)


RUTA_CIUDAD_KB = Path(__file__).resolve().parent / "ciudad.kb"
