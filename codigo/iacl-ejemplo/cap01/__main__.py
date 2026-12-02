"""Capítulo 01, práctica: cambia la medida de desempeño de R-1 y mira cómo cambia la conducta «racional».

Un agente racional elige la acción que maximiza su medida de desempeño. Aquí el mismo robot, en
el mismo mapa, elige la ruta del depósito a cada entrega con tres medidas distintas:

    cuadras     menos calles recorridas (no importa cuánto tarde cada una)
    minutos     menos tiempo total (el costo de cada calle del mapa)
    seguridad   menos minutos, pero cada calle del centro cuenta 10 minutos más (riesgo de choque)

    python -m cap01                 la tabla para las seis entregas
    python -m cap01 --hasta C       además dibuja las tres rutas a C
"""
import argparse

from busqueda import ProblemaRuta, costo_uniforme
from mundo.ciudad import Ciudad
from mundo.terminal import preparar_terminal, tabla, titulo

PENALIZACION_CENTRO = 10


class RutaSegura(ProblemaRuta):
    """Igual que ProblemaRuta, pero cada calle del centro (costo 3) suma una penalización."""

    def sucesores(self, estado):
        return [(d, s, c + (PENALIZACION_CENTRO if c == 3 else 0)) for d, s, c in self.ciudad.sucesores(estado)]


def elegir(ciudad, destino, medida):
    if medida == "cuadras":
        p = ProblemaRuta(ciudad, ciudad.deposito, destino, heuristica="cero", costos="pasos")
    elif medida == "minutos":
        p = ProblemaRuta(ciudad, ciudad.deposito, destino, heuristica="cero")
    else:
        p = RutaSegura(ciudad, ciudad.deposito, destino, heuristica="cero")
    return costo_uniforme(p).camino


def medir(ciudad, camino):
    """(cuadras, minutos reales, calles del centro) de una ruta."""
    tramos = list(zip(camino, camino[1:]))
    minutos = sum(ciudad.costo(a, b) for a, b in tramos)
    centro = sum(1 for a, b in tramos if ciudad.costo(a, b) == 3)
    return len(tramos), minutos, centro


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hasta", help="dibuja las tres rutas a esta entrega (A-F)")
    a = ap.parse_args(argv)
    c = Ciudad.cargar()
    medidas = ("cuadras", "minutos", "seguridad")
    print(titulo("La misma tarea con tres medidas de desempeño (cuadras / minutos / calles del centro)"))
    filas = []
    for letra, destino in sorted(c.entregas.items()):
        fila = [letra]
        for m in medidas:
            cu, mi, ce = medir(c, elegir(c, destino, m))
            fila.append(f"{cu} / {mi} / {ce}")
        filas.append(fila)
    print(tabla(["entrega", "medida: cuadras", "medida: minutos", "medida: seguridad"], filas))
    if a.hasta:
        destino = c.punto(a.hasta)
        for m in medidas:
            camino = elegir(c, destino, m)
            cu, mi, ce = medir(c, camino)
            print(titulo(f"Ruta a {a.hasta.upper()} con la medida «{m}»: {cu} cuadras, {mi} min, {ce} calles del centro"))
            print(c.dibujar(ruta=camino))


if __name__ == "__main__":
    main()
