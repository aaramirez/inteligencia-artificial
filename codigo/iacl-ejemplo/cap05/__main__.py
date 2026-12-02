"""Capítulo 05, práctica: recocido simulado en las 8 reinas (y sus parientes).

1. Ascenso de colinas: en cuántos tableros al azar llega a una solución y en cuántos se atasca;
   con movimientos laterales y con reinicios aleatorios.
2. Recocido simulado: tasa de éxito y pasos según la temperatura inicial y el ritmo de enfriamiento.
3. Algoritmo genético que ubica dos depósitos en la ciudad de R-1, comparado con el óptimo exacto.
Todo con semillas fijas: las cifras se repiten en cada corrida.

    python -m cap05
    python -m cap05 --tableros 200 --temperatura 3 --enfriamiento 0.99
"""
import argparse
import random

from local import ascenso_colinas, con_reinicios, genetico, haz_local, recocido_simulado
from local import reinas as q
from local.depositos import UbicarDepositos
from mundo.terminal import preparar_terminal, tabla, titulo


def resumen_colinas(n, laterales):
    exitos, pasos_ok, pasos_mal = 0, [], []
    for s in range(n):
        r = ascenso_colinas(q.al_azar(random.Random(s)), q.conflictos, q.vecinos, random.Random(10_000 + s),
                            laterales=laterales)
        (pasos_ok if r.exito else pasos_mal).append(r.pasos)
        exitos += r.exito
    prom = lambda xs: f"{sum(xs) / len(xs):.1f}" if xs else "-"
    return [f"laterales = {laterales}", f"{100 * exitos / n:.1f} %", prom(pasos_ok), prom(pasos_mal)]


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Búsqueda local.")
    ap.add_argument("--tableros", type=int, default=1000, help="tableros al azar para el ascenso de colinas")
    ap.add_argument("--corridas", type=int, default=100, help="corridas del recocido por configuración")
    ap.add_argument("--temperatura", type=float, default=None, help="probar solo esta temperatura inicial")
    ap.add_argument("--enfriamiento", type=float, default=None, help="probar solo este ritmo de enfriamiento")
    a = ap.parse_args(argv)

    print(titulo(f"8 reinas: ascenso de colinas por la máxima pendiente ({a.tableros} tableros al azar)"))
    filas = [resumen_colinas(a.tableros, 0), resumen_colinas(a.tableros, 100)]
    print(tabla(["variante", "resuelve", "pasos si resuelve", "pasos si se atasca"], filas))
    reinicios = [con_reinicios(q.al_azar, q.conflictos, q.vecinos, random.Random(s)).reinicios for s in range(100)]
    print(f"\nCon reinicios aleatorios resuelve siempre; en 100 corridas necesitó en promedio "
          f"{sum(reinicios) / 100:.1f} reinicios (máximo {max(reinicios)}).")

    print(titulo(f"8 reinas: recocido simulado ({a.corridas} corridas por fila, T <- T x enfriamiento)"))
    if a.temperatura is not None or a.enfriamiento is not None:
        configuraciones = [(a.temperatura or 2.0, a.enfriamiento or 0.995)]
    else:
        configuraciones = [(2.0, 0.995), (0.5, 0.995), (5.0, 0.995), (2.0, 0.99), (2.0, 0.95), (2.0, 0.9),
                           (2.0, 0.999)]
    filas = []
    for t0, alfa in configuraciones:
        exitos, pasos, finales = 0, 0, 0
        for s in range(a.corridas):
            rng = random.Random(s)
            r = recocido_simulado(q.al_azar(rng), q.conflictos, q.vecino_al_azar, rng, t0, alfa)
            exitos += r.exito
            pasos += r.pasos
            finales += r.costo
        filas.append([f"T0 = {t0:g}, enfriamiento = {alfa:g}", f"{100 * exitos / a.corridas:.0f} %",
                      f"{pasos / a.corridas:.0f}", f"{finales / a.corridas:.2f}"])
    print(tabla(["configuración", "resuelve", "pasos promedio", "conflictos al final"], filas))

    print(titulo("8 reinas: haz local con k estados (10 corridas por fila)"))
    filas = []
    for k in (1, 4, 10):
        res = [haz_local(q.al_azar, q.conflictos, q.vecinos, random.Random(s), k=k) for s in range(10)]
        filas.append([f"k = {k}", f"{sum(r.exito for r in res)} de 10", f"{sum(r.pasos for r in res) / 10:.1f}"])
    print(tabla(["haz", "resuelve", "pasos promedio"], filas))

    print(titulo("Ciudad de R-1: dónde poner 2 depósitos (suma de minutos a las 6 entregas)"))
    u = UbicarDepositos()
    optimo = u.optimo()
    print(f"Óptimo exacto (probando las 4950 parejas): {optimo}, costo {u.costo(optimo)}")
    filas = []
    for s in range(5):
        r = genetico(u.al_azar, u.aptitud, u.cruzar, u.mutar, random.Random(s), poblacion=20, prob_mutacion=0.2,
                     max_generaciones=60, elite=2)
        hc = con_reinicios(u.al_azar, u.costo, u.vecinos, random.Random(s), max_reinicios=0)
        filas.append([f"semilla {s}", str(r.estado), u.costo(r.estado), str(hc.estado), hc.costo])
    print(tabla(["corrida", "genético (60 generaciones)", "costo", "ascenso de colinas (1 intento)", "costo"], filas))


if __name__ == "__main__":
    main()
