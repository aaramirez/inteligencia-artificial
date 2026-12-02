"""El modelo propone y el verificador decide (capítulo 14).

Un «proponente» simulado (como un modelo de lenguaje) escribe un plan para el día de entregas de
R-1 en el formato de acciones del capítulo 13; un verificador clásico comprueba paso por paso
las precondiciones STRIPS y marca cada paso inválido con lo que le faltaba. Con esa crítica el
proponente corrige y vuelve a intentar: es el esquema «el modelo propone, el verificador
comprueba» (por ejemplo, LLM-Modulo, Kambhampati y otros, 2024).

Sin modelos de lenguaje ni claves de API: el proponente parte del plan correcto, le mete errores
típicos (con semilla fija) y en cada ronda arregla solo el primer paso que el verificador le marca.
"""
from __future__ import annotations

import random
from dataclasses import dataclass, field

from planificacion.entregas import planificar_dia
from planificacion.strips import ProblemaSTRIPS


@dataclass
class InformeVerificacion:
    valido: bool
    pasos: list = field(default_factory=list)      # (nombre, ok, precondiciones que faltaban)
    metas_faltantes: frozenset = frozenset()

    @property
    def invalidos(self):
        return [i for i, (_, ok, _) in enumerate(self.pasos) if not ok]

    def texto(self) -> str:
        lineas = []
        for i, (nombre, ok, faltan) in enumerate(self.pasos, 1):
            marca = "ok " if ok else "MAL"
            extra = "" if ok else f"   falta: {', '.join(sorted(faltan))}"
            lineas.append(f"{i:>3}. [{marca}] {nombre}{extra}")
        if self.metas_faltantes:
            lineas.append(f"     metas sin cumplir: {', '.join(sorted(self.metas_faltantes))}")
        lineas.append("PLAN VÁLIDO" if self.valido else "PLAN INVÁLIDO")
        return "\n".join(lineas)


def verificar(plan_nombres, problema: ProblemaSTRIPS) -> InformeVerificacion:
    """Comprueba un plan escrito como lista de nombres de acciones.

    Un paso con precondiciones que no se cumplen se marca y NO se aplica (el estado sigue igual),
    para poder seguir revisando los demás. Un nombre que no existe en el dominio también es inválido.
    """
    por_nombre = {a.nombre: a for a in problema.acciones}
    estado = problema.inicial
    inf = InformeVerificacion(True)
    for nombre in plan_nombres:
        a = por_nombre.get(nombre)
        if a is None:
            inf.pasos.append((nombre, False, frozenset({"(acción desconocida)"})))
            inf.valido = False
            continue
        if a.aplicable(estado):
            estado = a.aplicar(estado)
            inf.pasos.append((nombre, True, frozenset()))
        else:
            inf.pasos.append((nombre, False, a.pre - estado))
            inf.valido = False
    inf.metas_faltantes = problema.metas - estado
    if inf.metas_faltantes:
        inf.valido = False
    return inf


class ProponenteSimulado:
    """Escribe un plan con errores típicos de un modelo de lenguaje y los corrige de a uno."""

    TIPOS = ("olvida un paso", "cambia el orden", "cuenta mal la batería")

    def __init__(self, plan_correcto, semilla=0, errores=3):
        self.correcto = list(plan_correcto)
        rng = random.Random(semilla)
        self.borrador = list(plan_correcto)
        self.errores = []
        for _ in range(errores):
            tipo = rng.choice(self.TIPOS)
            if tipo == "olvida un paso":
                candidatos = [i for i, n in enumerate(self.borrador) if not n.startswith("Mover")]
                i = rng.choice(candidatos)
                self.errores.append(f"olvida «{self.borrador[i]}»")
                del self.borrador[i]
            elif tipo == "cambia el orden":
                i = rng.randrange(len(self.borrador) - 1)
                self.errores.append(f"invierte «{self.borrador[i]}» y «{self.borrador[i + 1]}»")
                self.borrador[i], self.borrador[i + 1] = self.borrador[i + 1], self.borrador[i]
            else:
                candidatos = [i for i, n in enumerate(self.borrador) if n.startswith("Mover")]
                i = rng.choice(candidatos)
                x, y, b = self.borrador[i][6:-1].split(",")
                nuevo = f"Mover({x},{y},{int(b) + 2})"
                self.errores.append(f"escribe «{nuevo}» en vez de «{self.borrador[i]}»")
                self.borrador[i] = nuevo

    def proponer(self):
        return list(self.borrador)

    def corregir(self, indice: int):
        """Con la crítica del verificador (el primer paso inválido), corrige UN error.

        El modelo simulado «entiende» la crítica y arregla el error más temprano de su borrador, que
        está en el paso señalado o antes: devuelve un paso olvidado, deshace un cambio de orden o
        corrige una cuenta. Un modelo real no tiene el plan correcto; aquí sirve para imitar que
        cada crítica lleva a una corrección.
        """
        b, c = self.borrador, self.correcto
        d = next((k for k in range(min(len(b), len(c))) if b[k] != c[k]), min(len(b), len(c)))
        if d >= len(b):                                   # le faltan pasos al final
            b.append(c[d])
        elif d + 1 < len(b) and d + 1 < len(c) and b[d] == c[d + 1] and b[d + 1] == c[d]:
            b[d], b[d + 1] = b[d + 1], b[d]               # deshace el cambio de orden
        elif d < len(c) and b[d] == (c[d + 1] if d + 1 < len(c) else None):
            b.insert(d, c[d])                             # devuelve el paso olvidado
        elif d < len(c):
            b[d] = c[d]                                   # corrige la cuenta
        else:
            del b[d:]                                     # sobran pasos


def proponer_y_verificar(semilla=0, errores=3, max_rondas=10):
    """Ronda a ronda: el proponente escribe, el verificador marca el primer error y el proponente corrige.

    Devuelve (lista de informes por ronda, proponente).
    """
    r = planificar_dia_cache()
    problema = r.problema
    prop = ProponenteSimulado([a.nombre for a in r.acciones], semilla, errores)
    rondas = []
    for _ in range(max_rondas):
        inf = verificar(prop.proponer(), problema)
        rondas.append(inf)
        if inf.valido:
            break
        if inf.invalidos:
            prop.corregir(inf.invalidos[0])
        else:
            prop.borrador = list(prop.correcto)   # solo faltaban metas: completa el final
    return rondas, prop


_CACHE = {}


def planificar_dia_cache():
    if "dia" not in _CACHE:
        _CACHE["dia"] = planificar_dia_mapa()
    return _CACHE["dia"]


def planificar_dia_mapa():
    from mundo.ciudad import Ciudad
    return planificar_dia(Ciudad.cargar())
