"""Pruebas de búsqueda local, juegos y CSP (capítulos 05 a 07)."""
import random

from csp import ac3, min_conflictos, vuelta_atras
from csp.problemas import SUDOKU_DIFICIL, SUDOKU_FACIL, franjas_de_entrega, mapa_australia, reinas, sudoku
from juegos import ArbolDeJuego, Contador, Gato, alfabeta, expectiminimax, mcts, minimax, ordenar_centro_primero
from local import ascenso_colinas, con_reinicios, genetico, recocido_simulado
from local import reinas as q
from local.depositos import UbicarDepositos


# ----- búsqueda local -----------------------------------------------------------
def test_conflictos():
    assert q.conflictos((0, 4, 7, 5, 2, 6, 1, 3)) == 0     # una solución conocida
    assert q.conflictos((0,) * 8) == 28


def test_ascenso_de_colinas_se_atasca_casi_siempre():
    exitos = sum(ascenso_colinas(q.al_azar(random.Random(s)), q.conflictos, q.vecinos, random.Random(10_000 + s)).exito
                 for s in range(1000))
    assert exitos == 137                       # 13,7 % (Russell y Norvig dan cerca del 14 %)


def test_reinicios_y_recocido():
    assert con_reinicios(q.al_azar, q.conflictos, q.vecinos, random.Random(1)).exito
    rng = random.Random(0)
    r = recocido_simulado(q.al_azar(rng), q.conflictos, q.vecino_al_azar, rng, 2.0, 0.999)
    assert r.exito


def test_depositos():
    u = UbicarDepositos()
    assert u.optimo() == ((5, 0), (4, 9))
    assert u.costo(((5, 0), (4, 9))) == 29
    r = genetico(u.al_azar, u.aptitud, u.cruzar, u.mutar, random.Random(2), poblacion=20, prob_mutacion=0.2,
                 max_generaciones=60, elite=2)
    assert u.costo(r.estado) == 29


# ----- juegos -------------------------------------------------------------------
def test_arbol_completo_del_gato():
    g = Gato()
    c = Contador()
    v, _ = minimax(g, g.inicial, c)
    assert (v, c.nodos, c.hojas) == (0, 549_946, 255_168)
    c = Contador()
    v, _ = alfabeta(g, g.inicial, c)
    assert (v, c.nodos) == (0, 18_297)
    c = Contador()
    v, a = alfabeta(g, g.inicial, c, ordenar=ordenar_centro_primero)
    assert (v, a, c.nodos) == (0, 4, 7_275)


def test_arbol_de_la_figura_y_azar():
    t = ArbolDeJuego([[3, 12, 8], [2, 4, 6], [14, 5, 2]])
    v, a = alfabeta(t, t.inicial)
    assert (v, a) == (3, 0)
    assert t.visitadas == [3, 12, 8, 2, 14, 5, 2]
    arbol = ("max", [("azar", [(0.5, ("min", [2, 4])), (0.5, ("min", [7, 1]))]),
                     ("azar", [(0.9, ("min", [3, 3])), (0.1, ("min", [0, 8]))])])
    assert abs(expectiminimax(arbol) - 2.7) < 1e-9


def test_alfabeta_no_pierde():
    g = Gato()
    s = g.resultado(g.inicial, 0)        # X en una esquina; O debe evitar perder
    v, a = alfabeta(g, s)
    assert v == 0 and a == 4             # la única respuesta que empata es el centro


def test_mcts_elige_el_centro():
    g = Gato()
    a, raiz = mcts(g, g.inicial, 1000, semilla=0)
    assert a == 4
    assert sum(h.visitas for h in raiz.hijos) == 1000


# ----- CSP ----------------------------------------------------------------------
def test_ac3_resuelve_el_sudoku_facil():
    c = sudoku(SUDOKU_FACIL)
    ok, doms = ac3(c)
    assert ok and all(len(d) == 1 for d in doms.values())
    assert c.es_solucion({v: d[0] for v, d in doms.items()})


def test_sudoku_dificil_con_mrv_y_mac():
    c = sudoku(SUDOKU_DIFICIL)
    sol, est = vuelta_atras(c, "mrv", "dominio", "mac")
    assert c.es_solucion(sol)
    assert (est.asignaciones, est.retrocesos) == (1096, 1015)


def test_vuelta_atras_sin_ayuda_en_sudoku_facil_es_lenta():
    c = sudoku(SUDOKU_FACIL)
    sol, est = vuelta_atras(c, "primera", "dominio", "adelante")
    assert c.es_solucion(sol) and (est.asignaciones, est.retrocesos) == (489, 408)


def test_australia_y_franjas():
    c = mapa_australia()
    sol, est = vuelta_atras(c, "mrv", "lcv", "adelante")
    assert c.es_solucion(sol) and est.retrocesos == 0
    f = franjas_de_entrega()
    sol, _ = vuelta_atras(f, "mrv", "dominio", "adelante")
    assert f.es_solucion(sol)
    assert sol == {"A": "09-10", "B": "09-10", "C": "10-11", "D": "12-13", "E": "11-12", "F": "12-13"}


def test_min_conflictos():
    for n in (8, 32):
        sol, _ = min_conflictos(reinas(n), semilla=0)
        assert sol is not None and reinas(n).es_solucion(sol)
