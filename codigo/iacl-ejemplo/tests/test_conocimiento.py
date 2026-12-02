"""Pruebas de lógica, sistemas expertos, redes bayesianas y decisiones (capítulos 08 a 12)."""
import pytest

from bayes import red_del_retraso
from decisiones import Decision, aversa
from expertos import Base, Sistema, combinar, red_de_reparto
from logica import BaseDePrimerOrden, BaseHorn, consecuencia, leer, mgu
from logica.obras import AgenteObras
from logica.primer_orden import RUTA_CIUDAD_KB
from logica.proposicional import escribir


# ----- lógica proposicional -------------------------------------------------------
def test_lectura_y_precedencia():
    assert leer("A & B | ~C => D") == ("implica", ("o", ("y", "A", "B"), ("no", "C")), "D")
    assert escribir(leer("P <=> Q")) == "P <=> Q"
    with pytest.raises(ValueError):
        leer("A & ")


def test_consecuencia():
    assert consecuencia("(P => Q) & P", "Q").resultado
    assert not consecuencia("P | Q", "P").resultado
    assert consecuencia("P & ~P", "Q").resultado       # de una contradicción se sigue cualquier cosa


def test_encadenamientos():
    kb = BaseHorn(["P => Q", "L & M => P", "B & L => M", "A & P => L", "A & B => L", "A", "B"])
    assert kb.adelante("Q").resultado and kb.atras("Q").resultado
    assert not kb.adelante("Z").resultado and not kb.atras("Z").resultado


def test_agente_de_obras():
    ag = AgenteObras().explorar()
    assert ag.con_obra == {(2, 1), (1, 3)}
    assert ag.visitados == [(0, 0), (0, 1), (0, 2), (0, 3), (1, 2), (1, 1), (1, 0), (2, 0)]
    assert len(ag.desconocidos()) == 6


# ----- primer orden ---------------------------------------------------------------
def test_unificacion():
    assert mgu("Conoce(Ines, ?x)", "Conoce(?y, Madre(?y))") == {"?x": ("Madre", "Ines"), "?y": "Ines"}
    assert mgu("Tramo(?x, ?x)", "Tramo(A, B)") is None
    assert mgu("Llega(?x, F(?x))", "Llega(?y, ?y)") is None          # prueba de ocurrencia


def test_base_de_la_ciudad():
    kb = BaseDePrimerOrden.desde_archivo(RUTA_CIUDAD_KB)
    r = kb.adelante()
    assert ("Entregable", "P2") in r.hechos and ("Entregable", "P4") not in r.hechos
    assert len(r.hechos) == 135 and r.rondas == 6
    assert list(kb.atras("Prioritario(?p)")) == [{"?p": "P1"}, {"?p": "P3"}]


# ----- sistemas expertos ----------------------------------------------------------
def test_estrategias_de_conflicto():
    base = Base.desde_archivo()
    hechos = ["no_avanza", "luz_bateria_roja", "gps_sin_senal", "se_pierde_en_el_centro"]
    esperado = {"orden": "diagnostico_llevar_a_recarga", "prioridad": "diagnostico_llevar_a_recarga",
                "especificidad": "diagnostico_llevar_a_recarga_en_grua", "reciente": "diagnostico_recalibrar_gps"}
    for estrategia, diag in esperado.items():
        assert list(Sistema(base).adelante(hechos, estrategia)) == [diag]


def test_consulta_y_explicacion():
    respuestas = {"no_avanza": True, "luz_bateria_roja": False, "ruedas_bloqueadas": True, "gps_sin_senal": True}
    s = Sistema(Base.desde_archivo())
    preguntas = []

    def responder(hecho, pregunta, por_que):
        preguntas.append((hecho, por_que))
        return respuestas.get(hecho, False)

    d = s.consultar(responder)
    assert d == {"diagnostico_enviar_tecnico": 0.72, "diagnostico_recalibrar_gps": 0.56}
    assert "R2" in s.como("diagnostico_enviar_tecnico")
    assert preguntas[0][0] == "no_avanza" and "R1" in preguntas[0][1]
    assert abs(combinar(0.7, 0.5) - 0.85) < 1e-12


def test_marcos():
    r = red_de_reparto()
    assert r.valor("R-1", "necesita_conductor") == (False, "robot_de_reparto")
    assert r.valor("R-1", "tiene_ruedas") == (True, "vehiculo")
    assert r.valor("dron_de_reparto", "tiene_ruedas") == (False, "dron_de_reparto")


# ----- redes bayesianas -----------------------------------------------------------
def test_red_bayesiana():
    red = red_del_retraso()
    assert red.enumerar("Retraso") == pytest.approx(0.25)
    assert red.enumerar("Averia", {"Retraso": True}) == pytest.approx(0.183, abs=1e-3)
    con_lluvia = red.enumerar("Averia", {"Retraso": True, "Lluvia": True})
    assert con_lluvia == pytest.approx(0.1016, abs=1e-4)
    assert con_lluvia < red.enumerar("Averia", {"Retraso": True})     # explicar descartando
    est, aceptadas = red.rechazo("Averia", {"Retraso": True}, 10_000, semilla=0)
    assert aceptadas == 2547 and abs(est - 0.183) < 0.01


# ----- decisiones -----------------------------------------------------------------
def test_utilidad_y_valor_de_la_informacion():
    d = Decision()
    assert d.mejor() == ("directa", -21.0)
    assert d.vpi_perfecta() == pytest.approx(4.0)
    assert d.pronostico()["vpi"] == pytest.approx(2.4)
    assert d.umbral() == pytest.approx(1 / 3, abs=1e-6)
    assert Decision(utilidad=aversa(10)).mejor()[0] == "soportales"
