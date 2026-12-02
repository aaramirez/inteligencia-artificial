"""Lógica proposicional para un agente basado en conocimiento (capítulo 08).

Las oraciones se escriben como texto y se traducen a tuplas:

    texto                       tupla
    P                           'P'
    ~P            (no)          ('no', 'P')
    P & Q         (y)           ('y', 'P', 'Q')
    P | Q         (o)           ('o', 'P', 'Q')
    P => Q        (implica)     ('implica', 'P', 'Q')
    P <=> Q       (equivale)    ('equivale', 'P', 'Q')

Precedencia, de más fuerte a más débil: ~, &, |, =>, <=>. Los paréntesis cambian el orden.

Inferencia (Russell y Norvig, AIMA 4.ª ed., cap. 7):
    consecuencia(kb, consulta)  verificación de modelos (TT-ENTAILS): KB |= consulta si la consulta es
                                verdadera en todos los modelos donde la KB es verdadera
    BaseHorn.adelante(q)        encadenamiento hacia adelante (PL-FC-ENTAILS) con cláusulas de Horn
    BaseHorn.atras(q)           encadenamiento hacia atrás
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

# ---------------------------------------------------------------------------
# Lectura de oraciones
# ---------------------------------------------------------------------------
_TOKEN = re.compile(r"\s*(<=>|=>|[~¬&|()]|[A-Za-z_][A-Za-z0-9_]*)")


def leer(texto: str):
    """Convierte texto en una oración (tupla). Lanza ValueError si no se entiende."""
    tokens, pos = [], 0
    texto = texto.strip()
    while pos < len(texto):
        m = _TOKEN.match(texto, pos)
        if not m:
            raise ValueError(f"no entiendo «{texto[pos:]}»")
        tokens.append(m.group(1))
        pos = m.end()
    i = 0

    def ver():
        return tokens[i] if i < len(tokens) else None

    def tomar(esperado=None):
        nonlocal i
        t = ver()
        if esperado and t != esperado:
            raise ValueError(f"esperaba «{esperado}» y encontré «{t}»")
        i += 1
        return t

    def equivale():
        izq = implica()
        while ver() == "<=>":
            tomar()
            izq = ("equivale", izq, implica())
        return izq

    def implica():
        izq = disyuncion()
        if ver() == "=>":
            tomar()
            return ("implica", izq, implica())     # asocia a la derecha
        return izq

    def disyuncion():
        partes = [conjuncion()]
        while ver() == "|":
            tomar()
            partes.append(conjuncion())
        return partes[0] if len(partes) == 1 else ("o", *partes)

    def conjuncion():
        partes = [negacion()]
        while ver() == "&":
            tomar()
            partes.append(negacion())
        return partes[0] if len(partes) == 1 else ("y", *partes)

    def negacion():
        if ver() in ("~", "¬"):
            tomar()
            return ("no", negacion())
        if ver() == "(":
            tomar("(")
            e = equivale()
            tomar(")")
            return e
        t = tomar()
        if t is None or not re.match(r"[A-Za-z_]", t):
            raise ValueError(f"esperaba un símbolo y encontré «{t}»")
        return t

    oracion = equivale()
    if i != len(tokens):
        raise ValueError(f"sobra «{' '.join(tokens[i:])}»")
    return oracion


def como_oracion(x):
    return leer(x) if isinstance(x, str) else x


def escribir(e) -> str:
    """La oración de vuelta a texto (con paréntesis donde hacen falta)."""
    if isinstance(e, str):
        return e
    op = e[0]
    if op == "no":
        return "~" + escribir(e[1]) if isinstance(e[1], str) else f"~({escribir(e[1])})"
    sep = {"y": " & ", "o": " | ", "implica": " => ", "equivale": " <=> "}[op]
    return sep.join(escribir(x) if isinstance(x, str) or x[0] == "no" else f"({escribir(x)})" for x in e[1:])


def simbolos(e) -> set:
    if isinstance(e, str):
        return {e}
    return set().union(*(simbolos(x) for x in e[1:]))


def evaluar(e, modelo: dict):
    """Valor de verdad de la oración en un modelo (dict símbolo -> bool).

    Si el modelo es parcial y el valor no está decidido, devuelve None (lógica de tres valores).
    """
    if isinstance(e, str):
        return modelo.get(e)
    op = e[0]
    if op == "no":
        v = evaluar(e[1], modelo)
        return None if v is None else not v
    if op == "y":
        valores = [evaluar(x, modelo) for x in e[1:]]
        return False if False in valores else (None if None in valores else True)
    if op == "o":
        valores = [evaluar(x, modelo) for x in e[1:]]
        return True if True in valores else (None if None in valores else False)
    if op == "implica":
        return evaluar(("o", ("no", e[1]), e[2]), modelo)
    if op == "equivale":
        a, b = evaluar(e[1], modelo), evaluar(e[2], modelo)
        return None if a is None or b is None else a == b
    raise ValueError(f"operador desconocido {op}")


# ---------------------------------------------------------------------------
# Base de conocimiento: decir y preguntar
# ---------------------------------------------------------------------------
@dataclass
class Verificacion:
    resultado: bool
    modelos: int = 0          # modelos completos revisados
    podados: int = 0          # ramas cortadas porque la KB ya era falsa con la asignación parcial


def consecuencia(kb, consulta) -> Verificacion:
    """TT-ENTAILS con poda: recorre las asignaciones de verdad símbolo por símbolo.

    Si con la asignación parcial la KB ya es falsa, ninguna extensión es modelo de la KB y la rama
    se corta (la versión del libro recorre las 2^n filas; el resultado es el mismo).
    """
    kb, consulta = como_oracion(kb), como_oracion(consulta)
    lista = sorted(simbolos(kb) | simbolos(consulta))
    v = Verificacion(True)

    def revisar(i, modelo):
        if evaluar(kb, modelo) is False:
            v.podados += 1
            return True
        if i == len(lista):
            v.modelos += 1
            return evaluar(consulta, modelo) is True     # aquí la KB es verdadera
        s = lista[i]
        return all(revisar(i + 1, {**modelo, s: valor}) for valor in (True, False))

    v.resultado = revisar(0, {})
    return v


class BaseDeConocimiento:
    """El ciclo decir-preguntar: el agente le DICE lo que percibe y le PREGUNTA qué hacer."""

    def __init__(self, oraciones=()):
        self.oraciones = []
        for o in oraciones:
            self.decir(o)

    def decir(self, oracion):
        self.oraciones.append(como_oracion(oracion))

    def como_una(self):
        if not self.oraciones:
            return ("o", "VERDADERO", ("no", "VERDADERO"))
        return self.oraciones[0] if len(self.oraciones) == 1 else ("y", *self.oraciones)

    def preguntar(self, consulta) -> bool:
        return consecuencia(self.como_una(), consulta).resultado


# ---------------------------------------------------------------------------
# Cláusulas de Horn: encadenamiento hacia adelante y hacia atrás
# ---------------------------------------------------------------------------
@dataclass
class Regla:
    premisas: tuple
    conclusion: str

    def __str__(self):
        return f"{' & '.join(self.premisas)} => {self.conclusion}" if self.premisas else self.conclusion


@dataclass
class Traza:
    resultado: bool
    pasos: list = field(default_factory=list)   # textos que cuentan qué se hizo, en orden


class BaseHorn:
    """Base de cláusulas definidas: hechos ('P') y reglas ('P & Q => R')."""

    def __init__(self, lineas=()):
        self.reglas: list[Regla] = []
        for l in lineas:
            self.agregar(l)

    def agregar(self, linea: str):
        if "=>" in linea:
            izq, der = linea.split("=>")
            premisas = tuple(p.strip() for p in izq.split("&"))
            self.reglas.append(Regla(premisas, der.strip()))
        else:
            self.reglas.append(Regla((), linea.strip()))

    def adelante(self, q: str) -> Traza:
        """PL-FC-ENTAILS: parte de los hechos y dispara cada regla cuando todas sus premisas se conocen.

        cuenta[r] = premisas de r todavía no probadas; cuando llega a 0, la conclusión entra a la agenda.
        """
        t = Traza(False)
        cuenta = {i: len(r.premisas) for i, r in enumerate(self.reglas)}
        inferido = set()
        agenda = [r.conclusion for r in self.reglas if not r.premisas]
        t.pasos.append(f"hechos iniciales: {', '.join(agenda)}")
        while agenda:
            p = agenda.pop(0)
            if p == q:
                t.resultado = True
                t.pasos.append(f"{q} probado")
                return t
            if p in inferido:
                continue
            inferido.add(p)
            for i, r in enumerate(self.reglas):
                if p in r.premisas:
                    cuenta[i] -= 1
                    if cuenta[i] == 0:
                        t.pasos.append(f"dispara {r}  ->  {r.conclusion}")
                        agenda.append(r.conclusion)
        t.pasos.append(f"agenda vacía: {q} no se deduce")
        return t

    def atras(self, q: str) -> Traza:
        """Encadenamiento hacia atrás: para probar q, busca una regla que concluya q y prueba sus premisas.

        Evita ciclos recordando las metas que están en curso; memoriza las ya probadas o fallidas.
        """
        t = Traza(False)
        probadas, fallidas = set(), set()

        def probar(meta, nivel, en_curso):
            sangria = "  " * nivel
            if meta in probadas:
                t.pasos.append(f"{sangria}{meta}: ya probado")
                return True
            if meta in fallidas or meta in en_curso:
                return False
            t.pasos.append(f"{sangria}meta {meta}")
            for r in self.reglas:
                if r.conclusion == meta:
                    if not r.premisas:
                        t.pasos.append(f"{sangria}  {meta} es un hecho")
                        probadas.add(meta)
                        return True
                    t.pasos.append(f"{sangria}  pruebo la regla {r}")
                    if all(probar(p, nivel + 2, en_curso | {meta}) for p in r.premisas):
                        probadas.add(meta)
                        t.pasos.append(f"{sangria}  {meta} probado")
                        return True
            fallidas.add(meta)
            t.pasos.append(f"{sangria}  {meta} no se puede probar")
            return False

        t.resultado = probar(q, 0, frozenset())
        return t
