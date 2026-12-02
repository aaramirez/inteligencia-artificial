"""Capítulo 10, práctica: el mini sistema experto que diagnostica por qué R-1 no entrega.

Sin argumentos corre una consulta de ejemplo con las respuestas ya dadas: muestra cada pregunta
con su «por qué», los diagnósticos con su factor de certeza y el «cómo» de cada uno. Después
compara las cuatro estrategias de resolución de conflictos hacia adelante.

    python -m cap10
    python -m cap10 --interactivo                 responde tú (s, n o "por qué")
    python -m cap10 --respuestas "no_avanza=s,luz_bateria_roja=s,gps_sin_senal=s"
    python -m cap10 --reglas mis_reglas.txt       otra base de reglas (copia expertos/reglas_r1.txt)
    python -m cap10 --red                         la red de marcos con herencia y excepciones
"""
import argparse

from expertos import RUTA_REGLAS_R1, Base, Sistema, red_de_reparto
from mundo.terminal import preparar_terminal, tabla, titulo

EJEMPLO = {"no_avanza": True, "luz_bateria_roja": False, "ruedas_bloqueadas": True, "gps_sin_senal": True}
HECHOS_ADELANTE = ["no_avanza", "luz_bateria_roja", "gps_sin_senal", "se_pierde_en_el_centro"]


def leer_respuestas(texto):
    r = {}
    for parte in filter(None, (p.strip() for p in texto.split(","))):
        k, v = parte.split("=")
        r[k.strip()] = v.strip().lower() in ("s", "si", "sí", "1", "true")
    return r


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Sistema experto de diagnóstico de R-1.")
    ap.add_argument("--interactivo", action="store_true")
    ap.add_argument("--respuestas", default=None)
    ap.add_argument("--reglas", default=str(RUTA_REGLAS_R1))
    ap.add_argument("--red", action="store_true")
    a = ap.parse_args(argv)
    base = Base.desde_archivo(a.reglas)

    if a.red:
        red = red_de_reparto()
        print(titulo("Red de marcos: valor de cada ranura y de qué marco se hereda"))
        ranuras = ["tiene_ruedas", "necesita_conductor", "energia", "carga_maxima_kg", "velocidad_max_kmh"]
        filas = []
        for m in ("R-1", "Veloz", "bicicleta_de_reparto", "dron_de_reparto"):
            fila = [m]
            for r in ranuras:
                v, origen = red.valor(m, r)
                fila.append("-" if v is None else f"{v} ({origen})")
            filas.append(fila)
        print(tabla(["marco"] + ranuras, filas))
        print("\ncadena de R-1:", " -> ".join(red.cadena("R-1")))
        return

    respuestas = EJEMPLO if a.respuestas is None else leer_respuestas(a.respuestas)
    sistema = Sistema(base)
    print(titulo("Consulta hacia atrás (estilo MYCIN)"))

    def responder(hecho, pregunta, por_que):
        if a.interactivo:
            while True:
                r = input(f"{pregunta} (s/n/por qué) ").strip().lower()
                if r.startswith("por") or r.startswith("?"):      # «por qué», «porque», «?»
                    print(por_que)
                    continue
                return r in ("s", "si", "sí")
        valor = respuestas.get(hecho, False)
        print(f"{pregunta}  ->  {'sí' if valor else 'no'}")
        print("    por qué: " + por_que.replace("\n", "\n             "))
        return valor

    diagnosticos = sistema.consultar(responder)
    print(titulo("Diagnósticos (factor de certeza)"))
    if not diagnosticos:
        print("ninguno supera el umbral de 0,2")
    for d, fc in diagnosticos.items():
        print(f"  {d}: {fc:.2f}")
    for d in diagnosticos:
        print(titulo(f"¿Cómo llegó a {d}?"))
        print(sistema.como(d))

    print(titulo(f"Hacia adelante con los hechos {', '.join(HECHOS_ADELANTE)}: cada estrategia, su diagnóstico"))
    filas = []
    for estrategia in ("orden", "prioridad", "especificidad", "reciente"):
        s = Sistema(base)
        d = s.adelante(HECHOS_ADELANTE, estrategia)
        primero = next(iter(d.items()), ("ninguno", 0))
        filas.append([estrategia, " ".join(s.disparadas), primero[0], f"{primero[1]:.2f}"])
    print(tabla(["estrategia", "reglas disparadas", "diagnóstico", "FC"], filas))
    s = Sistema(base)
    s.adelante(HECHOS_ADELANTE, "orden", parar_en_diagnostico=False)
    print("\nSi no se detiene en el primer diagnóstico, llega a todos:")
    for d, fc in s.diagnosticos().items():
        print(f"  {d}: {fc:.3f}")


if __name__ == "__main__":
    main()
