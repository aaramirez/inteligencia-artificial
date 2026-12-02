"""Capítulo 02, práctica: el tamaño del espacio de estados.

1. En la ciudad: cuántos nodos tiene el ÁRBOL de búsqueda desde el depósito hasta cada
   profundidad (los caminos, que repiten cruces) y cuántos ESTADOS distintos hay (los cruces).
2. En el 8-puzzle: cuántos estados son alcanzables desde la meta y a qué distancia están
   (búsqueda en anchura completa; tarda unos segundos).

    python -m cap02
    python -m cap02 --profundidad 14
"""
import argparse
import time
from collections import Counter

from busqueda import puzzle8
from mundo.ciudad import Ciudad
from mundo.terminal import preparar_terminal, tabla, titulo


def contar_arbol_y_estados(ciudad, profundidad_max):
    """Por profundidad d: nodos del árbol en el nivel d (caminos de d calles) y cruces distintos
    alcanzables con d calles o menos."""
    filas = []
    nivel = {ciudad.deposito: 1}          # cruce -> cuántos caminos de largo d terminan ahí
    alcanzados = {ciudad.deposito}
    acumulado = 1
    for d in range(profundidad_max + 1):
        if d > 0:
            siguiente = Counter()
            for cruce, n in nivel.items():
                for _, v, _ in ciudad.sucesores(cruce):
                    siguiente[v] += n
            nivel = siguiente
            alcanzados |= set(nivel)
            acumulado += sum(nivel.values())
        filas.append([d, sum(nivel.values()), acumulado, len(alcanzados)])
    return filas


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Tamaño del espacio de estados.")
    ap.add_argument("--profundidad", type=int, default=12)
    a = ap.parse_args(argv)
    c = Ciudad.cargar()
    print(titulo("Ciudad de R-1: árbol de búsqueda contra estados distintos, desde el depósito"))
    print(tabla(["profundidad", "nodos en el nivel", "nodos del árbol", "cruces distintos"],
                contar_arbol_y_estados(c, a.profundidad)))
    print("\nEl árbol cuenta caminos (ir y volver por la misma calle es otro nodo); la ciudad solo tiene 100 cruces.")

    print(titulo("8-puzzle: estados alcanzables desde la meta"))
    t = time.perf_counter()
    dist = puzzle8.profundidades()
    seg = time.perf_counter() - t
    por_d = Counter(dist.values())
    filas = [[d, por_d[d]] for d in sorted(por_d)]
    print(tabla(["distancia a la meta", "estados"], filas))
    total = f"{len(dist):,}".replace(",", " ")
    print(f"\nTotal: {total} estados alcanzables (9!/2 = 181 440); los más lejanos, a {max(por_d)} movimientos.")
    print(f"Búsqueda en anchura completa en {seg:.1f} s.")


if __name__ == "__main__":
    main()
