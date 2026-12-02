"""Capítulo 11, práctica: consultar la red bayesiana del retraso de una entrega.

1. Las probabilidades de todas las variables con distintas evidencias (inferencia exacta por
   enumeración), incluido el efecto «explicar descartando».
2. La misma consulta estimada con muestreo por rechazo, con más y más muestras.

    python -m cap11
    python -m cap11 --evidencia "Retraso=si,Averia=no"
"""
import argparse

from bayes import leer_evidencia, red_del_retraso
from mundo.terminal import preparar_terminal, tabla, titulo

SECUENCIA = ["", "Retraso=si", "Retraso=si,Lluvia=si", "Retraso=si,Trafico=si", "Retraso=si,Lluvia=no",
             "Lluvia=si", "Averia=si"]


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Red bayesiana del retraso.")
    ap.add_argument("--evidencia", action="append", help='por ejemplo "Retraso=si,Lluvia=no" (se puede repetir)')
    a = ap.parse_args(argv)
    red = red_del_retraso()

    print(titulo("P(variable = sí | evidencia), por enumeración exacta"))
    filas = []
    for texto in a.evidencia or SECUENCIA:
        e = leer_evidencia(texto)
        p = red.todas(e)
        filas.append([texto or "(ninguna)"] + [f"{p[v]:.4f}" for v in red.variables])
    print(tabla(["evidencia"] + red.variables, filas))
    if not a.evidencia:
        p1 = red.enumerar("Averia", {"Retraso": True})
        p2 = red.enumerar("Averia", {"Retraso": True, "Lluvia": True})
        print(f"\nExplicar descartando: ver el retraso sube la sospecha de avería de 0.05 a {p1:.3f}; "
              f"saber además que llueve la baja a {p2:.3f}, porque la lluvia (por el tráfico) ya explica el retraso.")

    print(titulo("Muestreo por rechazo: P(Averia | Retraso = sí), semilla 0"))
    exacta = red.enumerar("Averia", {"Retraso": True})
    filas = []
    for n in (100, 1000, 10_000, 100_000):
        est, aceptadas = red.rechazo("Averia", {"Retraso": True}, n, semilla=0)
        filas.append([n, aceptadas, f"{est:.4f}", f"{abs(est - exacta):.4f}"])
    print(tabla(["muestras", "aceptadas", "estimación", "error"], filas))
    print(f"\nValor exacto: {exacta:.4f}. Se descarta cerca del 75 % de las muestras: solo 1 de cada 4 tiene retraso.")


if __name__ == "__main__":
    main()
