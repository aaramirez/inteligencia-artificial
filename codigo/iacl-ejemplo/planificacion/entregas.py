"""El día de entregas de R-1 (capítulo 13): planificar, ejecutar, vigilar y replanificar.

Abstracción del mapa canónico: los lugares son el depósito, las entregas A-F y la recarga; ir de
un lugar a otro cuesta el tiempo de la ruta más barata por calles abiertas (minutos).

Átomos:   En(lugar)  Bateria(n)  Carga(n)  EnDeposito(p)  EnRobot(p)  Entregado(p)
Acciones (STRIPS, aterrizadas con números concretos):
    Mover(x, y, b)      pre En(x), Bateria(b)            costo = minutos de la ruta
                        efecto En(y), Bateria(b − consumo), −En(x), −Bateria(b)
    Cargar(p, n)        pre En(Deposito), EnDeposito(p), Carga(n)  (n < CAPACIDAD)        costo 1
    Entregar(p, n)      pre En(destino de p), EnRobot(p), Carga(n)                         costo 1
    Recargar(b)         pre En(Recarga), Bateria(b)  (b < BATERIA_LLENA)                  costo 10
Meta: los seis paquetes entregados y R-1 de vuelta en el depósito.

La batería se mide en niveles de 5 minutos de marcha: llena = 10 niveles (50 minutos). Un tramo
de d minutos gasta ceil(d / 5) niveles. R-1 lleva como mucho 3 paquetes a la vez.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

from busqueda import ProblemaRuta, a_estrella
from local.depositos import distancias_desde
from mundo.ciudad import Ciudad

from .strips import Accion, ProblemaSTRIPS, h_metas, planificar_adelante

MINUTOS_POR_NIVEL = 5
BATERIA_LLENA = 10
CAPACIDAD = 3
MINUTOS_RECARGA = 10


def consumo(minutos: int) -> int:
    return math.ceil(minutos / MINUTOS_POR_NIVEL)


def lugares_de(ciudad: Ciudad, extra: dict | None = None) -> dict:
    """{nombre: cruce} de los lugares con nombre (más los extra, por ejemplo {'Aqui': (4, 2)})."""
    lugares = {"Deposito": ciudad.deposito, **dict(sorted(ciudad.entregas.items())), "Recarga": ciudad.recarga}
    lugares.update(extra or {})
    return lugares


def matriz_de_distancias(ciudad: Ciudad, lugares: dict) -> dict:
    dist = {}
    for a, ca in lugares.items():
        d = distancias_desde(ciudad, ca)
        for b, cb in lugares.items():
            if a != b and cb in d:
                dist[(a, b)] = d[cb]
    return dist


def dominio_del_dia(ciudad: Ciudad, inicial=None, extra=None, paquetes=None) -> ProblemaSTRIPS:
    """Arma el problema STRIPS del día. `inicial` permite replanificar desde un estado intermedio."""
    lugares = lugares_de(ciudad, extra)
    dist = matriz_de_distancias(ciudad, lugares)
    paquetes = paquetes or {f"P{l}": l for l in sorted(ciudad.entregas)}   # PA va a A, PB a B...
    acciones = []
    for (x, y), d in dist.items():
        if y == "Aqui":
            continue                      # nadie necesita volver al punto donde se replanificó
        c = consumo(d)
        for b in range(c, BATERIA_LLENA + 1):
            acciones.append(Accion(f"Mover({x},{y},{b})", frozenset({f"En({x})", f"Bateria({b})"}),
                                   frozenset({f"En({y})", f"Bateria({b - c})"}),
                                   frozenset({f"En({x})", f"Bateria({b})"}), d))
    for p, destino in paquetes.items():
        for n in range(CAPACIDAD):
            acciones.append(Accion(f"Cargar({p},{n})",
                                   frozenset({"En(Deposito)", f"EnDeposito({p})", f"Carga({n})"}),
                                   frozenset({f"EnRobot({p})", f"Carga({n + 1})"}),
                                   frozenset({f"EnDeposito({p})", f"Carga({n})"}), 1))
        for n in range(1, CAPACIDAD + 1):
            acciones.append(Accion(f"Entregar({p},{n})",
                                   frozenset({f"En({destino})", f"EnRobot({p})", f"Carga({n})"}),
                                   frozenset({f"Entregado({p})", f"Carga({n - 1})"}),
                                   frozenset({f"EnRobot({p})", f"Carga({n})"}), 1))
    for b in range(BATERIA_LLENA):
        acciones.append(Accion(f"Recargar({b})", frozenset({"En(Recarga)", f"Bateria({b})"}),
                               frozenset({f"Bateria({BATERIA_LLENA})"}), frozenset({f"Bateria({b})"}),
                               MINUTOS_RECARGA))
    if inicial is None:
        inicial = frozenset({"En(Deposito)", f"Bateria({BATERIA_LLENA})", "Carga(0)"}
                            | {f"EnDeposito({p})" for p in paquetes})
    metas = frozenset({f"Entregado({p})" for p in paquetes} | {"En(Deposito)"})
    problema = ProblemaSTRIPS(frozenset(inicial), metas, acciones)
    problema.lugares, problema.distancias = lugares, dist
    return problema


def planificar_dia(ciudad: Ciudad, inicial=None, extra=None):
    """A* hacia adelante con la heurística «metas que faltan» (admisible aquí). Devuelve el Resultado."""
    p = dominio_del_dia(ciudad, inicial, extra)
    r = planificar_adelante(p, h_metas(p))
    r.problema = p
    return r


def describir(accion: Accion) -> str:
    """Texto corto para mostrar un paso del plan."""
    n = accion.nombre
    if n.startswith("Mover("):
        x, y, _ = n[6:-1].split(",")
        return f"ir de {x} a {y} ({accion.costo:g} min)"
    if n.startswith("Cargar("):
        return f"cargar {n[7:-1].split(',')[0]}"
    if n.startswith("Entregar("):
        return f"entregar {n[9:-1].split(',')[0]}"
    if n.startswith("Recargar("):
        return f"recargar ({accion.costo:g} min)"
    return n


# ---------------------------------------------------------------------------
# Ejecutar con vigilancia y replanificar
# ---------------------------------------------------------------------------
@dataclass
class Ejecucion:
    plan_original: list
    costo_original: float
    bitacora: list = field(default_factory=list)
    cierre: tuple | None = None
    replanes: list = field(default_factory=list)      # (lugar, plan nuevo, costo nuevo)
    minutos: float = 0                                # tiempo real total del día
    exito: bool = False


def _ruta(ciudad, a, b):
    return a_estrella(ProblemaRuta(ciudad, a, b)).camino


def ejecutar_dia(ciudad: Ciudad | None = None, cerrar_en_mover: int | None = 3, despues_de: int = 1,
                 calle=None) -> Ejecucion:
    """Ejecuta el plan del día calle por calle y vigila que la calle siguiente siga abierta.

    El imprevisto: mientras R-1 hace su movimiento número `cerrar_en_mover` (1, 2, 3...), después de
    recorrer `despues_de` calles, se cierra la calle que tiene adelante (o `calle`, si se indica).
    R-1 lo detecta antes de entrar, toma el cruce donde está como nuevo punto de partida («Aqui») y
    replanifica todo lo que falta con el mapa actualizado.
    Con cerrar_en_mover=None no pasa nada y el plan se ejecuta tal cual.
    """
    real = (ciudad or Ciudad.cargar()).copia()
    r = planificar_dia(real)
    ej = Ejecucion(r.acciones, r.costo)
    p = r.problema
    estado = p.inicial
    plan = list(r.acciones)
    lugares = dict(p.lugares)
    movimientos = 0
    i = 0
    while i < len(plan):
        a = plan[i]
        if not a.nombre.startswith("Mover("):
            estado = a.aplicar(estado)
            ej.minutos += a.costo
            ej.bitacora.append(f"{describir(a)}")
            i += 1
            continue
        movimientos += 1
        x, y, b = a.nombre[6:-1].split(",")
        camino = _ruta(real, lugares[x], lugares[y])
        recorrido = 0
        interrumpido = False
        for k in range(len(camino) - 1):
            c1, c2 = camino[k], camino[k + 1]
            if cerrar_en_mover == movimientos and k == despues_de and ej.cierre is None:
                cerrada = calle or (c1, c2)
                real = real.cerrar(*cerrada)
                ej.cierre = cerrada
                ej.bitacora.append(f"  ¡se cierra la calle {cerrada[0]}-{cerrada[1]}!")
            if not real.abierta(c1, c2):
                # Vigilancia: la precondición «la calle siguiente está abierta» falló.
                niveles = int(b) - consumo(recorrido)
                ej.bitacora.append(f"ir de {x} hacia {y}: recorre {k} calle(s) ({recorrido} min) y se detiene")
                ej.bitacora.append(f"  R-1 está en {c1} con batería {niveles}: replanifica")
                inicial = (estado - {f"En({x})", f"Bateria({b})"}) | {"En(Aqui)", f"Bateria({niveles})"}
                nuevo = planificar_dia(real, inicial, {"Aqui": c1})
                if not nuevo.exito:
                    ej.bitacora.append("  no hay plan posible")
                    return ej
                ej.replanes.append((c1, nuevo.acciones, nuevo.costo))
                lugares = dict(nuevo.problema.lugares)
                estado = nuevo.problema.inicial
                plan = list(nuevo.acciones)
                i = 0
                interrumpido = True
                break
            recorrido += real.costo(c1, c2)
            ej.minutos += real.costo(c1, c2)
        if interrumpido:
            continue
        estado = a.aplicar(estado)
        ej.bitacora.append(f"{describir(a)}")
        i += 1
    ej.exito = p.es_meta(estado) or all(m in estado for m in p.metas)
    return ej
