"""Los CSP del capítulo 07: coloreo de mapas, sudoku, n reinas y las franjas de entrega de R-1."""
from __future__ import annotations

from mundo.ciudad import Ciudad

from .nucleo import CSP


def distinto(a, x, b, y):
    return x != y


# ---------------------------------------------------------------------------
# Coloreo de mapas: el ejemplo clásico de Australia (AIMA, figura 6.1)
# ---------------------------------------------------------------------------
def mapa_australia(colores=("rojo", "verde", "azul")) -> CSP:
    vecinos = {
        "AO": ["TN", "AS"],                     # Australia Occidental
        "TN": ["AO", "AS", "Q"],                # Territorio del Norte
        "AS": ["AO", "TN", "Q", "NGS", "V"],    # Australia del Sur
        "Q": ["TN", "AS", "NGS"],               # Queensland
        "NGS": ["Q", "AS", "V"],                # Nueva Gales del Sur
        "V": ["AS", "NGS"],                     # Victoria
        "T": [],                                # Tasmania
    }
    return CSP(vecinos, {v: colores for v in vecinos}, vecinos, distinto, "mapa de Australia")


# ---------------------------------------------------------------------------
# Sudoku: 81 variables, dominio 1-9, todas distintas en fila, columna y caja
# ---------------------------------------------------------------------------
# Un sudoku fácil y uno difícil: grid1 y grid2 del ensayo de Peter Norvig «Solving Every Sudoku
# Puzzle» (norvig.com/sudoku.html; código en github.com/norvig/pytudes). '.' o '0' = casilla vacía.
SUDOKU_FACIL = "003020600900305001001806400008102900700000008006708200002609500800203009005010300"
SUDOKU_DIFICIL = "4.....8.5.3..........7......2.....6.....8.4......1.......6.3.7.5..2.....1.4......"


def celda(f, c):
    return f"F{f + 1}C{c + 1}"


def sudoku(texto: str) -> CSP:
    texto = texto.replace(".", "0")
    variables = [celda(f, c) for f in range(9) for c in range(9)]
    dominios, vecinos = {}, {}
    for f in range(9):
        for c in range(9):
            v = celda(f, c)
            d = int(texto[f * 9 + c])
            dominios[v] = [d] if d else list(range(1, 10))
            pares = set()
            for k in range(9):
                pares.add(celda(f, k))
                pares.add(celda(k, c))
            bf, bc = 3 * (f // 3), 3 * (c // 3)
            for i in range(bf, bf + 3):
                for j in range(bc, bc + 3):
                    pares.add(celda(i, j))
            pares.discard(v)
            vecinos[v] = sorted(pares)
    return CSP(variables, dominios, vecinos, distinto, "sudoku")


def dibujar_sudoku(valores) -> str:
    """valores: dict celda -> número, o dominios (dict celda -> lista); muestra '.' si no hay un único valor."""
    lineas = []
    for f in range(9):
        fila = []
        for c in range(9):
            v = valores.get(celda(f, c))
            if isinstance(v, list):
                v = v[0] if len(v) == 1 else None
            fila.append(str(v) if v else ".")
            if c in (2, 5):
                fila.append("|")
        lineas.append(" ".join(fila))
        if f in (2, 5):
            lineas.append("------+-------+------")
    return "\n".join(lineas)


# ---------------------------------------------------------------------------
# n reinas como CSP (para mínimos conflictos)
# ---------------------------------------------------------------------------
def reinas(n: int = 8) -> CSP:
    variables = list(range(n))       # columna de cada reina; el valor es la fila

    def compatibles(a, x, b, y):
        return x != y and abs(x - y) != abs(a - b)

    return CSP(variables, {v: list(range(n)) for v in variables},
               {v: [w for w in variables if w != v] for v in variables}, compatibles, f"{n} reinas")


# ---------------------------------------------------------------------------
# Franjas de entrega de R-1
# ---------------------------------------------------------------------------
FRANJAS = ("09-10", "10-11", "11-12", "12-13")

# Cuándo puede recibir cada cliente (restricción unaria: recorta el dominio).
DISPONIBLE = {
    "A": ("09-10", "10-11"),
    "B": ("09-10", "10-11", "11-12", "12-13"),
    "C": ("10-11", "11-12"),
    "D": ("11-12", "12-13"),
    "E": ("09-10", "10-11", "11-12"),
    "F": ("12-13",),
}
# C se entrega antes que E (el paquete de E sale del mismo cliente que recibe en C).
ANTES = [("C", "E")]
UMBRAL_MISMA_FRANJA = 12   # minutos: dos entregas comparten franja solo si están a esto o menos


def franjas_de_entrega(ciudad: Ciudad | None = None, umbral: int = UMBRAL_MISMA_FRANJA) -> CSP:
    """Asignar a cada entrega A-F una franja horaria.

    Restricciones:
      - unarias: la franja tiene que estar entre las que el cliente puede recibir (DISPONIBLE);
      - de orden: C en una franja anterior a la de E;
      - de distancia: dos entregas en la misma franja tienen que estar a `umbral` minutos o menos
        por la ruta más barata (si no, R-1 no llega a las dos en una hora con el resto del trabajo).
    """
    from local.depositos import distancias_desde
    ciudad = ciudad or Ciudad.cargar()
    letras = sorted(ciudad.entregas)
    dist = {a: distancias_desde(ciudad, ciudad.entregas[a]) for a in letras}
    lejos = {(a, b) for a in letras for b in letras if a != b and dist[a][ciudad.entregas[b]] > umbral}
    orden = set(ANTES)

    def compatibles(a, x, b, y):
        if (a, b) in orden and not FRANJAS.index(x) < FRANJAS.index(y):
            return False
        if (b, a) in orden and not FRANJAS.index(y) < FRANJAS.index(x):
            return False
        if x == y and (a, b) in lejos:
            return False
        return True

    vecinos = {a: sorted({b for b in letras if b != a and ((a, b) in lejos or (a, b) in orden or (b, a) in orden)})
               for a in letras}
    csp = CSP(letras, {a: list(DISPONIBLE[a]) for a in letras}, vecinos, compatibles, "franjas de entrega")
    csp.distancias = {(a, b): dist[a][ciudad.entregas[b]] for a in letras for b in letras if a != b}
    return csp


def que_restriccion(csp: CSP, a, x, b, y) -> str:
    """Explica en palabras por qué a=x y b=y chocan (para el laboratorio de franjas)."""
    if (a, b) in ANTES or (b, a) in ANTES:
        primero, despues = (a, b) if (a, b) in ANTES else (b, a)
        return f"{primero} tiene que ir antes que {despues}"
    if x == y:
        return f"{a} y {b} están a {csp.distancias[(a, b)]} min: no caben en la misma franja"
    return "compatibles"
