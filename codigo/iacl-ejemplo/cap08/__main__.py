"""Capítulo 08, práctica: R-1 deduce qué cruces son seguros.

1. El mundo de las obras ocultas (la esquina noroeste de la ciudad, 4 x 4): R-1 percibe
   vibraciones, se las dice a su base de conocimiento y le pregunta, por verificación de
   modelos, qué cruces son seguros y dónde hay obras.
2. Encadenamiento hacia adelante y hacia atrás con cláusulas de Horn: ¿puede salir R-1?

    python -m cap08
    python -m cap08 --obras "2,1;1,3;3,3"     cambia dónde están las obras
    python -m cap08 --pregunta LlevarCubierta  otra consulta para los encadenamientos
"""
import argparse

from logica import BaseHorn, consecuencia
from logica.obras import OBRAS, AgenteObras
from mundo.terminal import preparar_terminal, titulo

BASE_SALIDA = [
    "PaqueteCargado & BateriaOk & RutaLibre => PuedeSalir",
    "SensorBateriaVerde => BateriaOk",
    "SinObrasEnRuta & SinCierresEnRuta => RutaLibre",
    "MapaActualizado => SinCierresEnRuta",
    "ReporteMunicipal => SinObrasEnRuta",
    "Llueve => LlevarCubierta",
    "PaqueteCargado",
    "SensorBateriaVerde",
    "MapaActualizado",
    "ReporteMunicipal",
    "Llueve",
]


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Agentes lógicos.")
    ap.add_argument("--obras", default=None, help='dónde están las obras, por ejemplo "2,1;1,3"')
    ap.add_argument("--pregunta", default="PuedeSalir")
    a = ap.parse_args(argv)
    obras = OBRAS if a.obras is None else {tuple(int(v) for v in p.split(",")) for p in a.obras.split(";")}

    print(titulo("El mundo de las obras ocultas: x = 0..3 (oeste a este), y = 0..3 (norte a sur)"))
    ag = AgenteObras(obras).explorar()
    print("\n".join(ag.bitacora))
    print("\nLo que sabe R-1 al final (S seguro visitado, s seguro sin visitar, O obra deducida, ? no se sabe):")
    print(ag.dibujar())
    print(f"\nObras de verdad: {sorted(obras)}.  Cruces sin clasificar: {len(ag.desconocidos())}.")
    print(f"La base tiene {len(ag.kb.oraciones)} oraciones; la verificación de modelos revisó {ag.modelos} modelos.")
    print("R-1 se detiene cuando ya no puede PROBAR que otro cruce sea seguro: no arriesga.")

    print(titulo("Verificación de modelos de una consulta suelta"))
    v = consecuencia("(V_1_0 <=> (O_2_0 | O_1_1 | O_0_0)) & ~V_1_0", "~O_1_1")
    print(f"KB: (V_1_0 <=> (O_2_0 | O_1_1 | O_0_0)) & ~V_1_0    consulta: ~O_1_1  ->  {v.resultado} "
          f"({v.modelos} modelos de la KB revisados, {v.podados} ramas podadas)")

    kb = BaseHorn(BASE_SALIDA)
    print(titulo(f"Encadenamiento hacia adelante: ¿{a.pregunta}?"))
    t = kb.adelante(a.pregunta)
    print("\n".join(t.pasos))
    print(titulo(f"Encadenamiento hacia atrás: ¿{a.pregunta}?"))
    t = kb.atras(a.pregunta)
    print("\n".join(t.pasos))
    print(f"\nResultado: {t.resultado}. Hacia atrás no toca las reglas que no sirven para la pregunta "
          "(por ejemplo, la de la lluvia).")


if __name__ == "__main__":
    main()
