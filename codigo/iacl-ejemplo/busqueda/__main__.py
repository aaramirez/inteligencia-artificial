"""Busca una ruta en la ciudad de R-1 con el algoritmo que elijas y la dibuja.

    python -m busqueda --algoritmo a_estrella --desde deposito --hasta C
    python -m busqueda --todos --hasta E
"""
import argparse

from mundo.ciudad import Ciudad, preparar_terminal

from . import ALGORITMOS, ProblemaRuta


def main(argv=None):
    preparar_terminal()
    p = argparse.ArgumentParser(description="Busca una ruta en la ciudad de R-1.")
    p.add_argument("--algoritmo", choices=sorted(ALGORITMOS), default="a_estrella")
    p.add_argument("--todos", action="store_true", help="corre todos los algoritmos y los compara")
    p.add_argument("--desde", default="deposito", help="deposito, recarga, A-F o x,y")
    p.add_argument("--hasta", default="C")
    a = p.parse_args(argv)
    c = Ciudad.cargar()
    origen, destino = c.punto(a.desde), c.punto(a.hasta)
    nombres = list(ALGORITMOS) if a.todos else [a.algoritmo]
    for nombre in nombres:
        r = ALGORITMOS[nombre](ProblemaRuta(c, origen, destino))
        print(r.resumen())
    if not a.todos:
        print()
        print(c.dibujar(ruta=r.camino))


if __name__ == "__main__":
    main()
