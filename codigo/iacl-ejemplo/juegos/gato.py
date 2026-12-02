"""El gato (tres en raya) para el capítulo 06: R-1, de Reparto Ejemplo, contra Veloz.

Estado: (tablero, turno). El tablero es una tupla de 9 casillas leídas por filas, con 'X', 'O'
o ' '. Juega primero X (MAX). Las casillas se numeran así:

    1 | 2 | 3
    4 | 5 | 6
    7 | 8 | 9

Utilidad desde X: +1 si gana X, -1 si gana O, 0 si empatan.
"""
from __future__ import annotations

LINEAS = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))
VACIO = (" ",) * 9


class Gato:
    inicial = (VACIO, "X")

    def jugador(self, s):
        return s[1]

    def es_max(self, s):
        return s[1] == "X"

    def acciones(self, s):
        if self.ganador(s[0]):
            return []
        return [i for i, v in enumerate(s[0]) if v == " "]

    def resultado(self, s, a):
        tablero, turno = s
        if tablero[a] != " ":
            raise ValueError(f"la casilla {a + 1} está ocupada")
        nuevo = tablero[:a] + (turno,) + tablero[a + 1:]
        return (nuevo, "O" if turno == "X" else "X")

    @staticmethod
    def ganador(tablero):
        for a, b, c in LINEAS:
            if tablero[a] != " " and tablero[a] == tablero[b] == tablero[c]:
                return tablero[a]
        return None

    def es_terminal(self, s):
        return self.ganador(s[0]) is not None or " " not in s[0]

    def utilidad(self, s):
        g = self.ganador(s[0])
        return 1 if g == "X" else -1 if g == "O" else 0


def evaluar(s) -> float:
    """Función de evaluación para cortar la búsqueda: líneas todavía abiertas para X menos líneas
    abiertas para O, dividido entre 10 para que quede entre -1 y 1 (por debajo de ganar o perder).
    """
    t = s[0]
    g = Gato.ganador(t)
    if g:
        return 1 if g == "X" else -1
    abiertas_x = sum(1 for l in LINEAS if all(t[i] != "O" for i in l))
    abiertas_o = sum(1 for l in LINEAS if all(t[i] != "X" for i in l))
    return (abiertas_x - abiertas_o) / 10


def ordenar_centro_primero(s, acciones):
    """Orden de jugadas que ayuda a alfa-beta: centro, esquinas y luego bordes."""
    prioridad = {4: 0, 0: 1, 2: 1, 6: 1, 8: 1, 1: 2, 3: 2, 5: 2, 7: 2}
    return sorted(acciones, key=lambda a: prioridad[a])


def dibujar(tablero) -> str:
    filas = []
    for f in range(3):
        celdas = [tablero[f * 3 + c] if tablero[f * 3 + c] != " " else str(f * 3 + c + 1) for c in range(3)]
        filas.append(" " + " | ".join(celdas))
    return "\n---+---+---\n".join(filas)
