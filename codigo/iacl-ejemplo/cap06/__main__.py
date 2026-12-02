"""Capítulo 06, práctica: el gato (tres en raya) contra alfa-beta.

Sin argumentos muestra las cifras del capítulo: cuántos nodos mira minimax en el árbol completo
del gato y cuántos alfa-beta, con y sin buen orden de jugadas; el árbol de la figura clásica;
partidas automáticas entre Veloz y R-1 con distintas profundidades; y MCTS.
Con --jugar abre una partida en la terminal contra Veloz.

    python -m cap06
    python -m cap06 --jugar
    python -m cap06 --jugar --profundidad 2
"""
import argparse

from juegos import ArbolDeJuego, Contador, Gato, alfabeta, evaluar, expectiminimax, mcts, minimax, ordenar_centro_primero
from juegos.__main__ import main as jugar
from mundo.terminal import preparar_terminal, tabla, titulo


def partida(prof_x, prof_o):
    """X (R-1) y O (Veloz) juegan con alfa-beta limitado a esas profundidades (None = completo)."""
    g = Gato()
    s = g.inicial
    while not g.es_terminal(s):
        prof = prof_x if g.es_max(s) else prof_o
        _, a = alfabeta(g, s, profundidad=prof, evaluar=evaluar, ordenar=ordenar_centro_primero)
        s = g.resultado(s, a)
    gan = g.ganador(s[0])
    return "empate" if gan is None else ("gana R-1 (X)" if gan == "X" else "gana Veloz (O)")


def main(argv=None):
    preparar_terminal()
    ap = argparse.ArgumentParser(description="Gato y búsqueda adversaria.")
    ap.add_argument("--jugar", action="store_true", help="jugar contra Veloz en la terminal")
    ap.add_argument("--profundidad", type=int, default=None)
    ap.add_argument("--mcts", type=int, default=0)
    a, resto = ap.parse_known_args(argv)
    if a.jugar:
        extra = []
        if a.profundidad is not None:
            extra += ["--profundidad", str(a.profundidad)]
        if a.mcts:
            extra += ["--mcts", str(a.mcts)]
        return jugar(extra + resto)

    g = Gato()
    print(titulo("El árbol completo del gato desde el tablero vacío"))
    filas = []
    c = Contador()
    v, jug = minimax(g, g.inicial, c)
    filas.append(["minimax", v, jug + 1, c.nodos, c.hojas, "-"])
    c = Contador()
    v, jug = alfabeta(g, g.inicial, c)
    filas.append(["alfa-beta (casillas en orden 1..9)", v, jug + 1, c.nodos, c.hojas, c.podas])
    c = Contador()
    v, jug = alfabeta(g, g.inicial, c, ordenar=ordenar_centro_primero)
    filas.append(["alfa-beta (centro, esquinas, bordes)", v, jug + 1, c.nodos, c.hojas, c.podas])
    print(tabla(["algoritmo", "valor", "jugada", "nodos", "hojas", "podas"], filas))
    print("\nValor 0: con juego perfecto de los dos lados, el gato termina en empate.")

    print(titulo("El árbol de la figura clásica: [[3, 12, 8], [2, 4, 6], [14, 5, 2]]"))
    t = ArbolDeJuego([[3, 12, 8], [2, 4, 6], [14, 5, 2]])
    c = Contador()
    v, jug = alfabeta(t, t.inicial, c)
    print(f"valor {v}, jugada {jug}; hojas que miró alfa-beta: {t.visitadas} (no mira el 4 ni el 6)")
    arbol_azar = ("max", [("azar", [(0.5, ("min", [2, 4])), (0.5, ("min", [7, 1]))]),
                          ("azar", [(0.9, ("min", [3, 3])), (0.1, ("min", [0, 8]))])])
    print(f"expectiminimax de un árbol con azar: {expectiminimax(arbol_azar):g} "
          f"(rama 1: 0.5·2 + 0.5·1 = 1.5; rama 2: 0.9·3 + 0.1·0 = 2.7)")

    print(titulo("Partidas automáticas: R-1 (X) contra Veloz (O), alfa-beta con profundidad limitada"))
    filas = []
    for px, po in ((None, None), (None, 1), (1, None), (2, 2), (1, 1)):
        filas.append([f"R-1 {px or 'completo'} / Veloz {po or 'completo'}", partida(px, po)])
    print(tabla(["profundidades", "resultado"], filas))

    print(titulo("MCTS desde el tablero vacío: visitas de cada casilla"))
    filas = []
    for n in (100, 1000, 10000):
        jugada, raiz = mcts(g, g.inicial, n, semilla=0)
        visitas = {h.jugada + 1: h.visitas for h in raiz.hijos}
        filas.append([f"{n} simulaciones", jugada + 1] + [visitas.get(i, 0) for i in range(1, 10)])
    print(tabla(["simulaciones", "elige", "1", "2", "3", "4", "5", "6", "7", "8", "9"], filas))
    print("\nPara jugar: python -m cap06 --jugar   (o python -m juegos)")


if __name__ == "__main__":
    main()
