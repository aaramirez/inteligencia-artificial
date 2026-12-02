"""Capítulo 14, práctica: el árbol de pensamientos con un proponente simulado, y el verificador de planes.

1. Juego del 24: respuesta directa (un pensamiento tras otro, sin evaluar) contra búsqueda en
   anchura sobre pensamientos con haz de 1 y de 5. El proponente y el evaluador son simulados
   (sin modelos de lenguaje ni claves de API) y a veces se equivocan.
2. El modelo propone y el verificador decide: un plan del día de R-1 con errores, marcado paso por
   paso, y las rondas de corrección hasta que es válido.

    python -m cap14
    python -m cap14 --problemas 50 --semilla 3
    python -m cap14 --detalle 4,9,10,13
"""
import argparse
from fractions import Fraction

from hoy.arbol_pensamientos import ModeloSimulado, arbol_de_pensamientos, problemas, respuesta_directa
from hoy.verificador import proponer_y_verificar
from mundo.terminal import preparar_terminal, tabla, titulo


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="IA clásica dentro de la IA moderna.")
    ap.add_argument("--problemas", type=int, default=20)
    ap.add_argument("--semilla", type=int, default=0)
    ap.add_argument("--detalle", default=None, help="cuatro números separados por comas para ver el árbol")
    a = ap.parse_args(argv)

    ps = problemas(a.problemas, a.semilla)
    print(titulo(f"Juego del 24: {len(ps)} problemas resolubles (semilla {a.semilla})"))
    filas = []
    metodos = (("respuesta directa", lambda n, m: respuesta_directa(n, m)),
               ("árbol, haz 1", lambda n, m: arbol_de_pensamientos(n, m, haz=1)),
               ("árbol, haz 5", lambda n, m: arbol_de_pensamientos(n, m, haz=5)))
    for nombre, f in metodos:
        exitos = afirma = propuestos = cuenta = evaluador = haz = 0
        llamadas = 0
        for n in ps:
            m = ModeloSimulado(a.semilla)
            inf = f(n, m)
            exitos += inf.exito
            afirma += inf.afirmo_exito
            propuestos += inf.propuestos
            cuenta += inf.descartados_por_cuenta
            evaluador += inf.descartados_por_evaluador
            haz += inf.descartados_por_haz
            llamadas += m.llamadas_proponer + m.llamadas_evaluar
        filas.append([nombre, f"{exitos} de {len(ps)}", propuestos, cuenta, evaluador, haz, llamadas])
    print(tabla(["método", "resuelve", "pensamientos", "cuenta mal", "evaluador: imposible", "fuera del haz",
                 "llamadas al modelo"], filas))
    print("\n«cuenta mal»: el verificador aritmético descartó un pensamiento con un error de cuenta del proponente.")

    numeros = [int(x) for x in (a.detalle or ",".join(map(str, ps[0]))).split(",")]
    print(titulo(f"Detalle con {' '.join(map(str, numeros))}"))
    m = ModeloSimulado(a.semilla)
    d = respuesta_directa(numeros, m)
    print("respuesta directa: " + "; ".join(map(str, d.pasos))
          + ("  -> 24, correcto" if d.exito else ("  -> dice 24, pero la cuenta está mal" if d.afirmo_exito
                                                   else "  -> no llega a 24")))
    m = ModeloSimulado(a.semilla)
    t = arbol_de_pensamientos(numeros, m)
    for i, nivel in enumerate(t.niveles, 1):
        print(f"nivel {i}, estados conservados: {' | '.join(nivel) if nivel else '(ninguno)'}")
    print("árbol de pensamientos: " + ("; ".join(map(str, t.pasos)) if t.exito else "no encontró solución"))
    print(f"(se descartaron {t.descartados_por_cuenta} por cuenta mal, {t.descartados_por_evaluador} por el "
          f"evaluador y {t.descartados_por_haz} por no entrar en el haz)")

    print(titulo("El modelo propone, el verificador decide: plan del día de R-1"))
    rondas, prop = proponer_y_verificar(semilla=a.semilla)
    print("errores que metió el proponente simulado:")
    for e in prop.errores:
        print(f"  - {e}")
    print("\nprimera propuesta, revisada por el verificador:")
    print(rondas[0].texto())
    print("\nrondas:")
    for i, inf in enumerate(rondas, 1):
        if inf.valido:
            print(f"  ronda {i}: plan válido")
        else:
            j = inf.invalidos[0] if inf.invalidos else None
            detalle = (f"primer paso inválido: {j + 1}. {inf.pasos[j][0]} (falta {', '.join(sorted(inf.pasos[j][2]))})"
                       if j is not None else "metas sin cumplir")
            print(f"  ronda {i}: {len(inf.invalidos)} pasos inválidos; {detalle}")


if __name__ == "__main__":
    main()
