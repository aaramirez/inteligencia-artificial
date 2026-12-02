"""Capítulo 13, práctica: planificar el día de entregas de R-1 y replanificar cuando se cierra una calle.

1. El plan óptimo del día (A* hacia adelante sobre acciones STRIPS): recoger, entregar, recargar.
2. La ejecución con vigilancia: a mitad del plan se cierra la calle que R-1 tiene adelante;
   R-1 lo detecta, replanifica desde donde está y termina el día.
3. Mundo de bloques (anomalía de Sussman): hacia adelante contra hacia atrás, nodo por nodo.

    python -m cap13
    python -m cap13 --cerrar-en 2 --despues-de 3      el cierre llega en otro momento
    python -m cap13 --sin-cierre
"""
import argparse
import time

from mundo.ciudad import Ciudad
from mundo.terminal import preparar_terminal, tabla, titulo
from planificacion.bloques import sussman
from planificacion.entregas import BATERIA_LLENA, CAPACIDAD, MINUTOS_POR_NIVEL, describir, ejecutar_dia, planificar_dia
from planificacion.strips import h_metas, h_relajada, planificar_adelante, planificar_atras


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Planificación automática.")
    ap.add_argument("--cerrar-en", type=int, default=3, help="número de movimiento durante el que se cierra la calle")
    ap.add_argument("--despues-de", type=int, default=1, help="calles recorridas en ese movimiento antes del cierre")
    ap.add_argument("--sin-cierre", action="store_true")
    a = ap.parse_args(argv)
    c = Ciudad.cargar()

    print(titulo("El día de R-1: plan óptimo"))
    print(f"Batería llena: {BATERIA_LLENA} niveles de {MINUTOS_POR_NIVEL} min; carga máxima: {CAPACIDAD} paquetes; "
          "recarga solo en R (9,5).")
    t = time.perf_counter()
    r = planificar_dia(c)
    seg = time.perf_counter() - t
    print(f"{len(r.problema.acciones)} acciones aterrizadas; A* expandió {r.expandidos} estados en {seg:.1f} s.\n")
    for i, accion in enumerate(r.acciones, 1):
        print(f"{i:>3}. {describir(accion):<32} {accion.nombre}")
    print(f"\nCosto del plan: {r.costo:g} minutos, {len(r.acciones)} acciones.")

    print(titulo("Ejecución con vigilancia"))
    ej = ejecutar_dia(c, None if a.sin_cierre else a.cerrar_en, a.despues_de)
    for linea in ej.bitacora:
        print(linea)
    if ej.replanes:
        lugar, plan, costo = ej.replanes[0]
        print(f"\nPlan nuevo desde {lugar}: {costo:g} minutos para lo que faltaba.")
    print(f"Día terminado: {'sí' if ej.exito else 'no'}. Tiempo real: {ej.minutos:g} min "
          f"(el plan original decía {ej.costo_original:g}).")

    print(titulo("Mundo de bloques: anomalía de Sussman (C sobre A; meta A sobre B sobre C)"))
    p = sussman()
    filas = []
    for nombre, res in (("adelante, anchura", planificar_adelante(p, algoritmo="anchura")),
                        ("adelante, A* sin heurística", planificar_adelante(p)),
                        ("adelante, A* + metas que faltan", planificar_adelante(p, h_metas(p))),
                        ("adelante, A* + h_max (relajada)", planificar_adelante(p, h_relajada(p))),
                        ("adelante, A* + h_add (relajada)", planificar_adelante(p, h_relajada(p, sum))),
                        ("atrás, regresión en anchura", planificar_atras(p))):
        filas.append([nombre, len(res.acciones), res.expandidos, res.generados, " ".join(map(str, res.acciones))])
    print(tabla(["planificador", "acciones", "expandidos", "generados", "plan"], filas))


if __name__ == "__main__":
    main()
