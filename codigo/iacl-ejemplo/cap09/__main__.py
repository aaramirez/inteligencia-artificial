"""Capítulo 09, práctica: reglas de primer orden sobre la ciudad de R-1.

1. Unificación paso a paso de pares de expresiones (y dónde fallan).
2. Encadenamiento hacia adelante sobre logica/ciudad.kb: todo lo que se deduce, ronda por ronda.
3. Encadenamiento hacia atrás: preguntas con variables.

    python -m cap09
    python -m cap09 --pregunta "Llega(D, ?z)"
    python -m cap09 --kb mi_ciudad.kb --pregunta "Entregable(?p)"
"""
import argparse
from collections import Counter

from logica.primer_orden import RUTA_CIUDAD_KB, BaseDePrimerOrden, escribir, mgu
from mundo.terminal import preparar_terminal, titulo

PARES = [
    ("Destino(P1, ?d)", "Destino(?p, C)"),
    ("Conoce(Ines, ?x)", "Conoce(?y, Madre(?y))"),
    ("Tramo(?x, ?x)", "Tramo(A, B)"),
    ("Llega(?x, F(?x))", "Llega(?y, ?y)"),
]


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Lógica de primer orden.")
    ap.add_argument("--kb", default=str(RUTA_CIUDAD_KB), help="archivo de la base de conocimiento")
    ap.add_argument("--pregunta", action="append", help="consulta (se puede repetir)")
    a = ap.parse_args(argv)

    print(titulo("Unificación"))
    for x, y in PARES:
        traza = []
        theta = mgu(x, y, traza)
        res = "falla" if theta is None else "{" + ", ".join(f"{k}/{escribir(v)}" for k, v in theta.items()) + "}"
        print(f"{x}  con  {y}  ->  {res}")
        for paso in traza:
            print(f"    {paso}")

    kb = BaseDePrimerOrden.desde_archivo(a.kb)
    print(titulo(f"Encadenamiento hacia adelante sobre {a.kb.replace(chr(92), '/').split('/')[-1]}"))
    print(f"{len(kb.hechos)} hechos y {len(kb.reglas)} reglas al empezar.")
    r = kb.adelante()
    por_ronda = Counter(ronda for _, _, ronda in r.nuevos)
    for ronda in sorted(por_ronda):
        print(f"ronda {ronda}: {por_ronda[ronda]} hechos nuevos")
    print(f"punto fijo tras {r.rondas} rondas: {len(r.hechos)} hechos en total.")
    interesantes = [h for h, _, _ in r.nuevos if h[0] in ("Entregable", "Prioritario")]
    print("deducidos:", ", ".join(escribir(h) for h in interesantes))
    llega = sorted(h[2] for h, _, _ in r.nuevos if h[0] == "Llega" and h[1] == "Deposito")
    print("R-1 llega desde el depósito a:", ", ".join(llega))

    print(titulo("Encadenamiento hacia atrás"))
    for q in a.pregunta or ["Entregable(?p)", "Prioritario(?p)", "Entregable(P4)", "Pasa(C, ?y)"]:
        respuestas = list(kb.atras(q))
        if not respuestas:
            print(f"{q}  ->  no se puede probar")
        elif respuestas == [{}]:
            print(f"{q}  ->  sí")
        else:
            print(f"{q}  ->  " + "; ".join(", ".join(f"{k} = {escribir(v)}" for k, v in s.items()) for s in respuestas))


if __name__ == "__main__":
    main()
