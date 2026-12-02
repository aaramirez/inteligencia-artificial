"""Pruebas de planificación y del capítulo de la IA clásica hoy (capítulos 13 y 14), y de que cada
solución de práctica corre de punta a punta."""
import importlib
import io
from contextlib import redirect_stdout

import pytest

from hoy.arbol_pensamientos import ModeloSimulado, arbol_de_pensamientos, problemas, resoluble, respuesta_directa
from hoy.verificador import proponer_y_verificar, verificar
from planificacion.bloques import sussman
from planificacion.entregas import ejecutar_dia, planificar_dia
from planificacion.strips import h_relajada, planificar_adelante, planificar_atras
from mundo.ciudad import Ciudad


def test_sussman_adelante_y_atras():
    p = sussman()
    plan = ["BajarAMesa(C,A)", "Mover(B,Mesa,C)", "Mover(A,Mesa,B)"]
    assert [a.nombre for a in planificar_adelante(p, algoritmo="anchura").acciones] == plan
    assert [a.nombre for a in planificar_atras(p).acciones] == plan
    assert planificar_adelante(p, h_relajada(p)).expandidos == 4


@pytest.fixture(scope="module")
def dia():
    return planificar_dia(Ciudad.cargar())


def test_plan_del_dia(dia):
    assert dia.exito and dia.costo == 128 and len(dia.acciones) == 24
    nombres = [a.nombre for a in dia.acciones]
    assert sum(n.startswith("Recargar") for n in nombres) == 2


def test_replanificacion():
    ej = ejecutar_dia()
    assert ej.exito
    assert ej.cierre == ((5, 9), (6, 9))
    assert ej.minutos == 132 and ej.costo_original == 128
    assert ejecutar_dia(cerrar_en_mover=None).minutos == 128


def test_verificador(dia):
    nombres = [a.nombre for a in dia.acciones]
    assert verificar(nombres, dia.problema).valido
    malo = nombres[:]
    malo[4], malo[3] = malo[3], malo[4]          # entregar antes de llegar
    inf = verificar(malo, dia.problema)
    assert not inf.valido and inf.invalidos[0] == 3
    rondas, prop = proponer_y_verificar(semilla=0)
    assert len(rondas) == 4 and rondas[-1].valido and len(prop.errores) == 3


def test_arbol_de_pensamientos():
    ps = problemas(20, 0)
    assert all(resoluble(list(map(__import__("fractions").Fraction, p))) for p in ps)
    directa = sum(respuesta_directa(n, ModeloSimulado(0)).exito for n in ps)
    haz1 = sum(arbol_de_pensamientos(n, ModeloSimulado(0), haz=1).exito for n in ps)
    haz5 = sum(arbol_de_pensamientos(n, ModeloSimulado(0), haz=5).exito for n in ps)
    assert (directa, haz1, haz5) == (0, 6, 10)


ARGUMENTOS = {
    "cap01": ["--hasta", "C"], "cap02": ["--profundidad", "6"], "cap03": ["--tamanos", "10"],
    "cap04": ["--instancias", "3", "--profundidades", "4,8"], "cap05": ["--tableros", "50", "--corridas", "5"],
    "cap06": [], "cap07": ["--tope", "2000"], "cap08": [], "cap09": [], "cap10": [], "cap11": [], "cap12": [], "cap13": [],
    "cap14": ["--problemas", "5"],
}


@pytest.mark.parametrize("cap", sorted(ARGUMENTOS))
def test_cada_solucion_corre(cap):
    modulo = importlib.import_module(f"{cap}.__main__")
    salida = io.StringIO()
    with redirect_stdout(salida):
        modulo.main(ARGUMENTOS[cap])
    assert len(salida.getvalue()) > 200
