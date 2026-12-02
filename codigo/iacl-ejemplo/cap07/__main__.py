"""Capítulo 07, práctica: el sudoku con y sin AC-3 (y los otros CSP del capítulo).

1. Sudoku fácil y difícil: qué deja AC-3 solo, y cuántas asignaciones y retrocesos necesita la
   vuelta atrás con cada combinación de heurística e inferencia.
2. Coloreo del mapa de Australia, con la traza de asignaciones.
3. Franjas de entrega de R-1: la solución, lo que tacha AC-3 y por qué chocan dos entregas.
4. Mínimos conflictos en las n reinas.

    python -m cap07
    python -m cap07 --lento        deja terminar la vuelta atrás sin ayuda en el sudoku fácil (unos 30 s)
"""
import argparse
import time

from csp import ac3, min_conflictos, vuelta_atras
from csp.problemas import (SUDOKU_DIFICIL, SUDOKU_FACIL, dibujar_sudoku, franjas_de_entrega, mapa_australia,
                           que_restriccion, reinas, sudoku)
from mundo.terminal import preparar_terminal, tabla, titulo

TOPE = 50_000     # asignaciones: más allá se abandona la corrida


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Problemas de satisfacción de restricciones.")
    ap.add_argument("--lento", action="store_true", help="deja terminar la vuelta atrás sin ayuda en el sudoku fácil")
    ap.add_argument("--tope", type=int, default=TOPE, help="asignaciones antes de abandonar una corrida")
    a = ap.parse_args(argv)

    for nombre, texto in (("fácil", SUDOKU_FACIL), ("difícil", SUDOKU_DIFICIL)):
        c = sudoku(texto)
        tope = 2_000_000 if a.lento and nombre == "fácil" else a.tope
        print(titulo(f"Sudoku {nombre}"))
        print(dibujar_sudoku(c.dominios))
        ok, doms = ac3(c)
        fijas = sum(1 for d in doms.values() if len(d) == 1)
        dadas = sum(1 for d in c.dominios.values() if len(d) == 1)
        print(f"\nAC-3 solo: de {dadas} casillas dadas pasa a {fijas} casillas con un único valor posible."
              + ("  ¡Lo resuelve sin buscar!" if fijas == 81 else ""))
        if fijas == 81:
            print(dibujar_sudoku(doms))
        filas = []
        combinaciones = [("primera", "ninguna", None), ("primera", "ninguna", "ac3"), ("primera", "adelante", None),
                         ("mrv", "ninguna", None), ("mrv", "adelante", None), ("mrv", "mac", None)]
        for sel, inf, previo in combinaciones:
            t = time.perf_counter()
            sol, est = vuelta_atras(c, sel, "dominio", inf, dominios=doms if previo else None,
                                    max_asignaciones=tope)
            seg = time.perf_counter() - t
            etiqueta = f"{'MRV' if sel == 'mrv' else 'en orden'} + {inf}" + (" (tras AC-3)" if previo else "")
            if sol is None:
                filas.append([etiqueta, f"> {tope}", "-", f"{seg:.1f}", "abandonada"])
            else:
                filas.append([etiqueta, est.asignaciones, est.retrocesos, f"{seg:.2f}",
                              "resuelto" if c.es_solucion(sol) else "MAL"])
        print(tabla(["vuelta atrás con", "asignaciones", "retrocesos", "segundos", "resultado"], filas))

    print(titulo("Mapa de Australia con 3 colores (MRV + valor menos restrictivo + verificación hacia adelante)"))
    c = mapa_australia()
    sol, est = vuelta_atras(c, "mrv", "lcv", "adelante")
    print("orden de asignación:", ", ".join(f"{v}={x}" for ev, v, x in est.traza if ev == "asigna"))
    print(f"asignaciones {est.asignaciones}, retrocesos {est.retrocesos}, valores tachados {est.podados}")

    print(titulo("Franjas de entrega de R-1"))
    c = franjas_de_entrega()
    print("dominios iniciales (cuándo puede recibir cada cliente):")
    for v in c.variables:
        print(f"  {v}: {', '.join(c.dominios[v])}")
    ok, doms = ac3(c)
    print("\ndespués de AC-3:")
    for v in c.variables:
        print(f"  {v}: {', '.join(doms[v])}")
    sol, est = vuelta_atras(c, "mrv", "dominio", "adelante")
    print("\nsolución:", ", ".join(f"{v} {sol[v]}" for v in c.variables))
    print("ejemplos de choques:")
    for (x, vx, y, vy) in (("C", "11-12", "E", "10-11"), ("A", "10-11", "E", "10-11"), ("B", "12-13", "D", "12-13")):
        print(f"  {x}={vx} y {y}={vy}: {que_restriccion(c, x, vx, y, vy)}")

    print(titulo("Mínimos conflictos en las n reinas (semilla 0)"))
    filas = []
    for n in (8, 16, 32, 64):
        sol, est = min_conflictos(reinas(n), semilla=0)
        filas.append([f"{n} reinas", est.pasos, "resuelto" if sol else "no"])
    print(tabla(["problema", "pasos", "resultado"], filas))


if __name__ == "__main__":
    main()
