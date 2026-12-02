"""Juega al gato en la terminal contra Veloz, que piensa con alfa-beta (o con MCTS).

    python -m juegos                      tú juegas con X y empiezas
    python -m juegos --o                  tú juegas con O (Veloz empieza)
    python -m juegos --profundidad 2      Veloz solo mira 2 jugadas adelante (más fácil de ganarle)
    python -m juegos --mcts 200           Veloz usa MCTS con 200 simulaciones por jugada
"""
import argparse

from mundo.ciudad import preparar_terminal

from .adversaria import Contador, alfabeta
from .gato import Gato, dibujar, evaluar, ordenar_centro_primero
from .mcts import mcts


def jugada_de_veloz(juego, estado, profundidad, simulaciones, semilla):
    if simulaciones:
        a, raiz = mcts(juego, estado, simulaciones, semilla)
        detalle = ", ".join(f"{h.jugada + 1}:{h.visitas}" for h in sorted(raiz.hijos, key=lambda h: h.jugada))
        return a, f"MCTS, visitas por casilla {detalle}"
    c = Contador()
    v, a = alfabeta(juego, estado, c, profundidad=profundidad, evaluar=evaluar, ordenar=ordenar_centro_primero)
    return a, f"alfa-beta miró {c.nodos} nodos, valor {v:+g}"


def main(argv=None):
    preparar_terminal()
    p = argparse.ArgumentParser(description="Gato contra Veloz.")
    p.add_argument("--o", action="store_true", help="jugar con O (Veloz abre con X)")
    p.add_argument("--profundidad", type=int, default=None, help="límite de profundidad de Veloz")
    p.add_argument("--mcts", type=int, default=0, metavar="N", help="Veloz usa MCTS con N simulaciones")
    p.add_argument("--semilla", type=int, default=0)
    a = p.parse_args(argv)
    juego = Gato()
    estado = juego.inicial
    humano = "O" if a.o else "X"
    turno_n = 0
    while not juego.es_terminal(estado):
        print("\n" + dibujar(estado[0]) + "\n")
        if juego.jugador(estado) == humano:
            libres = [i + 1 for i in juego.acciones(estado)]
            texto = input(f"Tu jugada ({humano}), casilla {libres}: ").strip()
            if not texto.isdigit() or int(texto) not in libres:
                print("Casilla no válida.")
                continue
            estado = juego.resultado(estado, int(texto) - 1)
        else:
            jugada, detalle = jugada_de_veloz(juego, estado, a.profundidad, a.mcts, a.semilla + turno_n)
            print(f"Veloz juega en {jugada + 1} ({detalle})")
            estado = juego.resultado(estado, jugada)
        turno_n += 1
    print("\n" + dibujar(estado[0]) + "\n")
    g = juego.ganador(estado[0])
    print("Empate." if g is None else ("Ganaste." if g == humano else "Ganó Veloz."))


if __name__ == "__main__":
    main()
