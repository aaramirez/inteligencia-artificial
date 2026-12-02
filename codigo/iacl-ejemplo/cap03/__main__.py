"""Capítulo 03, práctica: cuántos nodos expande cada búsqueda a ciegas en la ciudad de R-1.

1. Del depósito a cada entrega, con anchura, profundidad, costo uniforme, profundización
   iterativa y bidireccional: costo de la ruta, calles, nodos expandidos y memoria.
2. La misma búsqueda en ciudades más grandes (variantes de n x n derivadas del mapa canónico,
   sin calles cerradas): cómo crecen el trabajo y la memoria.

    python -m cap03
    python -m cap03 --hasta E --dibujar profundidad
"""
import argparse

from busqueda import ProblemaRuta, anchura, bidireccional, costo_uniforme, profundidad, profundizacion_iterativa
from mundo.ciudad import Ciudad, ciudad_ampliada
from mundo.terminal import preparar_terminal, tabla, titulo

TOPE_IDS = 300_000     # expansiones: más allá, la profundización iterativa se abandona


def algoritmos():
    return {
        "anchura": anchura,
        "profundidad": profundidad,
        "costo uniforme": costo_uniforme,
        "prof. iterativa": lambda p: profundizacion_iterativa(p, max_expandidos=TOPE_IDS),
        "bidireccional": bidireccional,
    }


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Búsqueda no informada en la ciudad.")
    ap.add_argument("--hasta", default=None, help="solo esta entrega (A-F)")
    ap.add_argument("--dibujar", default=None, help="dibuja la ruta y el orden de expansión de un algoritmo")
    ap.add_argument("--tamanos", default="10,20,30", help="lados de las ciudades ampliadas")
    a = ap.parse_args(argv)
    c = Ciudad.cargar()
    letras = [a.hasta.upper()] if a.hasta else sorted(c.entregas)

    print(titulo("Del depósito a cada entrega (mapa canónico)"))
    filas = []
    for letra in letras:
        for nombre, f in algoritmos().items():
            r = f(ProblemaRuta(c, c.deposito, c.entregas[letra], heuristica="cero"))
            filas.append([f"{letra}  {nombre}", r.costo, r.pasos, r.expandidos, r.generados, r.memoria])
    print(tabla(["entrega y algoritmo", "costo", "calles", "expandidos", "generados", "memoria"], filas))

    print(titulo("Ciudades más grandes: del depósito a la entrega E (escalada)"))
    filas = []
    for n in (int(x) for x in a.tamanos.split(",")):
        cn = ciudad_ampliada(n)
        for nombre, f in algoritmos().items():
            r = f(ProblemaRuta(cn, cn.deposito, cn.entregas["E"], heuristica="cero"))
            if r.notas.get("cortado"):
                filas.append([f"{n}x{n}  {nombre}", "-", "-", f"> {TOPE_IDS}", "-", r.memoria])
            else:
                filas.append([f"{n}x{n}  {nombre}", r.costo, r.pasos, r.expandidos, r.generados, r.memoria])
    print(tabla(["ciudad y algoritmo", "costo", "calles", "expandidos", "generados", "memoria"], filas))
    print("\nmemoria = máximo de nodos guardados a la vez (tabla de alcanzados; en la profundización, la pila).")

    if a.dibujar:
        nombres = {"anchura": "anchura", "profundidad": "profundidad", "costo_uniforme": "costo uniforme",
                   "profundizacion_iterativa": "prof. iterativa", "bidireccional": "bidireccional"}
        nombre = nombres[a.dibujar]
        destino = c.entregas[letras[0]]
        r = algoritmos()[nombre](ProblemaRuta(c, c.deposito, destino, heuristica="cero"))
        print(titulo(f"{nombre}: en qué turno se expandió cada cruce (0 = el primero; '.' = nunca)"))
        print(orden_en_cuadricula(c, r.orden))
        print(titulo(f"{nombre}: la ruta a {letras[0]} (costo {r.costo:g}, {r.pasos} calles)"))
        print(c.dibujar(ruta=r.camino))


def orden_en_cuadricula(ciudad, orden) -> str:
    """Una cuadrícula con el turno de expansión de cada cruce (el primero que se expandió es 0)."""
    turno = {}
    for i, cruce in enumerate(orden):
        turno.setdefault(cruce, i)
    lineas = ["     " + "".join(f"{x:>4}" for x in range(ciudad.ancho))]
    for y in range(ciudad.alto):
        celdas = "".join(f"{turno[(x, y)] if (x, y) in turno else '.':>4}" for x in range(ciudad.ancho))
        lineas.append(f"{y:>4} {celdas}")
    return "\n".join(lineas)


if __name__ == "__main__":
    main()
