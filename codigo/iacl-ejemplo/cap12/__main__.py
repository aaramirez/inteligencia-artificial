"""Capítulo 12, práctica: utilidad esperada y valor de la información.

R-1 lleva un paquete a C por la ruta directa (15 min sin lluvia, 45 con lluvia) o por los
soportales (25 min siempre). P(lluvia) = 0,20.

1. Utilidad esperada de cada ruta y la decisión, con actitud neutral y con aversión al riesgo.
2. Valor de la información perfecta (saber si llueve) y de un pronóstico imperfecto.
3. El umbral de P(lluvia) a partir del cual conviene cambiar de ruta.

    python -m cap12
    python -m cap12 --p-lluvia 0.4 --sensibilidad 0.9 --especificidad 0.95 --costo-consulta 1
"""
import argparse

from decisiones import Decision, aversa, neutral
from mundo.terminal import preparar_terminal, tabla, titulo


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Utilidades y decisiones.")
    ap.add_argument("--p-lluvia", type=float, default=0.20)
    ap.add_argument("--sensibilidad", type=float, default=0.8, help="P(pronóstico dice lluvia | llueve)")
    ap.add_argument("--especificidad", type=float, default=0.9, help="P(pronóstico dice seco | no llueve)")
    ap.add_argument("--costo-consulta", type=float, default=3.0, help="minutos que cuesta consultar el pronóstico")
    ap.add_argument("--tau", type=float, default=10.0, help="aversión al riesgo: u(t) = -exp(t/tau)")
    a = ap.parse_args(argv)

    print(titulo(f"Utilidad esperada con P(lluvia) = {a.p_lluvia:g}"))
    filas = []
    for etiqueta, u in (("neutral: u(t) = -t", neutral), (f"aversa: u(t) = -exp(t/{a.tau:g})", aversa(a.tau))):
        d = Decision(p_lluvia=a.p_lluvia, utilidad=u)
        mejor, _ = d.mejor()
        for ruta in d.tiempos:
            filas.append([f"{etiqueta}  {ruta}", f"{d.tiempo_esperado(ruta):.1f}",
                          f"{d.utilidad_esperada(ruta):.3f}", "<- elige" if ruta == mejor else ""])
    print(tabla(["actitud y ruta", "minutos esperados", "utilidad esperada", ""], filas))
    print("\nCon aversión al riesgo, la ruta segura gana aunque en promedio tarde más.")

    d = Decision(p_lluvia=a.p_lluvia)
    print(titulo("Valor de la información (actitud neutral, en minutos)"))
    print(f"Sin información: elige «{d.mejor()[0]}», tiempo esperado {-d.mejor()[1]:.2f} min.")
    print(f"Información perfecta (saber si llueve): VPI = {d.vpi_perfecta():.2f} min.")
    pr = d.pronostico(a.sensibilidad, a.especificidad)
    filas = []
    for caso in ("dice lluvia", "dice seco"):
        c = pr[caso]
        filas.append([caso, f"{c['probabilidad']:.3f}", f"{c['p_lluvia']:.3f}", c["ruta"], f"{-c['ue']:.2f}"])
    print(f"\nPronóstico con sensibilidad {a.sensibilidad:g} y especificidad {a.especificidad:g}:")
    print(tabla(["pronóstico", "P(pronóstico)", "P(lluvia | pronóstico)", "ruta", "minutos esperados"], filas))
    vpi = pr["vpi"]
    print(f"\nVPI del pronóstico = {vpi:.2f} min. Consultarlo cuesta {a.costo_consulta:g} min: "
          + ("conviene consultarlo." if vpi > a.costo_consulta else "no conviene: decide sin mirar."))

    print(titulo("Umbral de decisión"))
    u = d.umbral()
    print(f"Con actitud neutral, la ruta directa conviene mientras P(lluvia) < {u:.4f}; por encima, los soportales.")
    ua = Decision(utilidad=aversa(a.tau)).umbral()
    print(f"Con aversión al riesgo (tau = {a.tau:g}), el umbral baja a {ua:.4f}.")


if __name__ == "__main__":
    main()
