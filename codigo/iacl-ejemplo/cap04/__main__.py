"""Capítulo 04, práctica: el valor de una buena heurística.

1. En la ciudad: costo uniforme, voraz, A* e IDA* del depósito a cada entrega (h = Manhattan).
2. El peso de la heurística: A* con f = g + w·h para w de 0 a 5, del depósito a E.
3. 8-puzzle: A* con h1 (fichas fuera de lugar) contra h2 (distancia Manhattan), sobre instancias
   con profundidad de solución conocida (elegidas con semilla fija), y el factor de ramificación
   efectivo b*, calculado con los nodos generados (como la tabla clásica de Russell y Norvig).

    python -m cap04
    python -m cap04 --instancias 50 --semilla 7
"""
import argparse
import time

from busqueda import ProblemaRuta, a_estrella, costo_uniforme, ida_estrella, voraz
from busqueda import puzzle8
from mundo.ciudad import Ciudad
from mundo.terminal import preparar_terminal, tabla, titulo


def ramificacion_efectiva(n: float, d: int) -> float:
    """b* tal que un árbol uniforme de profundidad d tiene n + 1 nodos: n + 1 = 1 + b + b² + ... + b^d."""
    if d == 0:
        return 0.0
    lo, hi = 1.0, max(2.0, n)
    for _ in range(100):
        b = (lo + hi) / 2
        total = sum(b ** i for i in range(d + 1))
        lo, hi = (b, hi) if total < n + 1 else (lo, b)
    return (lo + hi) / 2


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Búsqueda informada.")
    ap.add_argument("--instancias", type=int, default=20, help="instancias del 8-puzzle por profundidad")
    ap.add_argument("--semilla", type=int, default=0)
    ap.add_argument("--profundidades", default="4,8,12,16,20")
    a = ap.parse_args(argv)
    c = Ciudad.cargar()

    print(titulo("Ciudad: del depósito a cada entrega (h = distancia Manhattan, admisible)"))
    filas = []
    for letra, destino in sorted(c.entregas.items()):
        for nombre, f in (("costo uniforme", costo_uniforme), ("voraz", voraz), ("A*", a_estrella),
                          ("IDA*", ida_estrella)):
            r = f(ProblemaRuta(c, c.deposito, destino))
            filas.append([f"{letra}  {nombre}", r.costo, r.expandidos, r.memoria])
    print(tabla(["entrega y algoritmo", "costo", "expandidos", "memoria"], filas))

    print(titulo("Peso de la heurística: A* con f = g + w·h, del depósito a E"))
    filas = []
    for w in (0, 0.5, 1, 1.5, 2, 3, 5):
        r = a_estrella(ProblemaRuta(c, c.deposito, c.entregas["E"]), peso=w)
        filas.append([f"w = {w:g}", r.costo, r.expandidos])
    print(tabla(["peso", "costo de la ruta", "expandidos"], filas))

    print(titulo(f"8-puzzle: nodos expandidos en promedio ({a.instancias} instancias por profundidad, semilla {a.semilla})"))
    t = time.perf_counter()
    dist = puzzle8.profundidades()
    filas = []
    for d in (int(x) for x in a.profundidades.split(",")):
        casos = puzzle8.instancias(d, a.instancias, a.semilla, dist)
        prom, gen = {}, {}
        for h in ("fuera_de_lugar", "manhattan"):
            total = 0
            for s in casos:
                r = a_estrella(puzzle8.Puzzle8(s, heuristica=h))
                assert r.costo == d, "A* con heurística admisible debe ser óptimo"
                total += r.expandidos
                gen[h] = gen.get(h, 0) + r.generados
            prom[h] = total / len(casos)
            gen[h] /= len(casos)
        filas.append([d, f"{prom['fuera_de_lugar']:.1f}", f"{prom['manhattan']:.1f}",
                      f"{gen['fuera_de_lugar']:.1f}", f"{gen['manhattan']:.1f}",
                      f"{ramificacion_efectiva(gen['fuera_de_lugar'], d):.2f}",
                      f"{ramificacion_efectiva(gen['manhattan'], d):.2f}"])
    print(tabla(["profundidad", "expandidos h1", "expandidos h2", "generados h1", "generados h2",
                 "b* h1", "b* h2"], filas))
    print(f"\nh1 = fichas fuera de lugar; h2 = distancia Manhattan. Todo en {time.perf_counter() - t:.1f} s.")


if __name__ == "__main__":
    main()
