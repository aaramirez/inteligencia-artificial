"""Pruebas del mapa canónico y de las búsquedas (capítulos 02 a 04)."""
import json

import pytest

from busqueda import (ALGORITMOS, ProblemaRuta, a_estrella, anchura, bidireccional, costo_uniforme, ida_estrella,
                      profundizacion_iterativa, voraz)
from busqueda import puzzle8
from mundo.ciudad import RUTA_MAPA, Ciudad, ciudad_ampliada


@pytest.fixture(scope="module")
def ciudad():
    return Ciudad.cargar()


def test_formato_del_json():
    datos = json.loads(RUTA_MAPA.read_text(encoding="utf-8"))
    assert datos["ancho"] == datos["alto"] == 10
    assert datos["deposito"] == [0, 0]
    assert datos["recarga"] == [9, 5]
    assert sorted(datos["entregas"]) == list("ABCDEF")
    assert len(datos["calles"]) == 180
    claves = set()
    for c in datos["calles"]:
        a, b = tuple(c["de"]), tuple(c["a"])
        assert a < b, "cada calle se escribe con 'de' menor que 'a'"
        assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1, "las calles unen cruces vecinos"
        assert isinstance(c["costo"], int) and c["costo"] in (1, 2, 3)
        assert isinstance(c["cerrada"], bool)
        claves.add((a, b))
    assert len(claves) == 180
    assert sum(c["cerrada"] for c in datos["calles"]) == 8


def test_mapa_conexo_y_sucesores(ciudad):
    vistos, pila = {ciudad.deposito}, [ciudad.deposito]
    while pila:
        for _, v, _ in ciudad.sucesores(pila.pop()):
            if v not in vistos:
                vistos.add(v)
                pila.append(v)
    assert len(vistos) == 100
    assert ciudad.sucesores((0, 0)) == [("este", (1, 0), 1), ("sur", (0, 1), 1)]
    assert ciudad.costo((4, 4), (5, 4)) == 3
    assert ciudad.costo_minimo() == 1
    assert not ciudad.abierta((2, 1), (3, 1))


def test_cerrar_no_cambia_el_original(ciudad):
    otra = ciudad.cerrar((0, 0), (1, 0))
    assert not otra.abierta((0, 0), (1, 0))
    assert ciudad.abierta((0, 0), (1, 0))


def test_dibujo(ciudad):
    texto = ciudad.dibujar()
    assert texto.splitlines()[1].startswith(" 0  @-1-")
    assert texto.count("X") == 8


def test_ciudad_ampliada():
    c = ciudad_ampliada(20)
    assert (c.ancho, c.alto) == (20, 20)
    assert len(c.calles()) == 2 * 20 * 19
    assert c.entregas["E"] == (15, 15)        # 7·19/9 = 14,8 se redondea a 15


COSTOS_OPTIMOS = {"A": 12, "B": 19, "C": 15, "D": 7, "E": 19, "F": 13}


@pytest.mark.parametrize("letra", list("ABCDEF"))
def test_los_optimos_coinciden(ciudad, letra):
    costos = {f.__name__: f(ProblemaRuta(ciudad, ciudad.deposito, ciudad.entregas[letra])).costo
              for f in (costo_uniforme, a_estrella, bidireccional, ida_estrella)}
    assert set(costos.values()) == {COSTOS_OPTIMOS[letra]}, costos


def test_anchura_y_profundizacion_dan_menos_calles(ciudad):
    for destino in ciudad.entregas.values():
        p = ProblemaRuta(ciudad, ciudad.deposito, destino, heuristica="cero")
        assert anchura(p).pasos == profundizacion_iterativa(p).pasos


def test_cifras_del_capitulo_03(ciudad):
    p = ProblemaRuta(ciudad, ciudad.deposito, ciudad.entregas["C"], heuristica="cero")
    r = anchura(p)
    assert (r.costo, r.pasos, r.expandidos) == (18, 9, 28)
    r = costo_uniforme(p)
    assert (r.costo, r.expandidos) == (15, 52)
    r = profundizacion_iterativa(p)
    assert (r.expandidos, r.notas["limite"]) == (637, 9)


def test_a_estrella_expande_menos_que_costo_uniforme(ciudad):
    for destino in ciudad.entregas.values():
        p = ProblemaRuta(ciudad, ciudad.deposito, destino)
        assert a_estrella(p).expandidos <= costo_uniforme(p).expandidos
    r = a_estrella(ProblemaRuta(ciudad, ciudad.deposito, ciudad.entregas["E"]))
    assert (r.costo, r.expandidos) == (19, 53)


def test_voraz_no_es_optima(ciudad):
    r = voraz(ProblemaRuta(ciudad, ciudad.deposito, ciudad.entregas["E"]))
    assert r.costo == 32 and r.expandidos == 17


def test_manhattan_es_admisible(ciudad):
    from local.depositos import distancias_desde
    for destino in ciudad.entregas.values():
        reales = distancias_desde(ciudad, destino)
        p = ProblemaRuta(ciudad, ciudad.deposito, destino)
        assert all(p.h(c) <= reales[c] for c in ciudad.cruces())


def test_todos_los_algoritmos_estan_registrados():
    assert sorted(ALGORITMOS) == sorted(["anchura", "profundidad", "costo_uniforme", "profundizacion_iterativa",
                                         "bidireccional", "voraz", "a_estrella", "ida_estrella"])


def test_puzzle8():
    dist = puzzle8.profundidades()
    assert len(dist) == 181_440
    assert max(dist.values()) == 31
    s = puzzle8.instancias(12, 1, 0, dist)[0]
    r1 = a_estrella(puzzle8.Puzzle8(s, heuristica="fuera_de_lugar"))
    r2 = a_estrella(puzzle8.Puzzle8(s, heuristica="manhattan"))
    assert r1.costo == r2.costo == 12
    assert r2.expandidos <= r1.expandidos
    assert puzzle8.fuera_de_lugar(puzzle8.META) == puzzle8.distancia_manhattan(puzzle8.META) == 0
