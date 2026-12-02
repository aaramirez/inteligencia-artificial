"""El mundo de las obras ocultas (capítulo 08): R-1 deduce qué cruces son seguros.

Variante derivada del mapa canónico: la esquina noroeste de la ciudad, los cruces x = 0..3,
y = 0..3, con el depósito en (0, 0). En algunos cruces hay obras que el robot no ve (si entra,
se queda atascado). Lo único que percibe es una VIBRACIÓN en el suelo cuando alguno de los
cruces vecinos (norte, este, sur u oeste) tiene una obra. Es la idea del «mundo del wumpus» de
Russell y Norvig con otro decorado.

Símbolos: O_x_y = «hay obra en (x, y)»; V_x_y = «R-1 percibe vibración en (x, y)».
Por cada cruce visitado el agente le dice a la base:
    V_x_y <=> (O de cada vecino, unidas con |)      la física de las vibraciones
    V_x_y  o  ~V_x_y                                 lo que percibió
y además ~O_0_0 (en el depósito no hay obra).
Para saber si un cruce es seguro le pregunta si la base implica ~O_x_y (verificación de modelos).
"""
from __future__ import annotations

from .proposicional import BaseDeConocimiento, consecuencia

TAMANO = 4
OBRAS = {(2, 1), (1, 3)}       # dónde están de verdad (el agente no lo sabe)


def vecinos(c, n=TAMANO):
    x, y = c
    return [(a, b) for a, b in ((x, y - 1), (x + 1, y), (x, y + 1), (x - 1, y)) if 0 <= a < n and 0 <= b < n]


def o(c):
    return f"O_{c[0]}_{c[1]}"


def v(c):
    return f"V_{c[0]}_{c[1]}"


class AgenteObras:
    def __init__(self, obras=OBRAS, n=TAMANO, inicio=(0, 0)):
        self.obras, self.n = set(obras), n
        self.kb = BaseDeConocimiento([f"~{o(inicio)}"])
        self.pos = inicio
        self.visitados = []
        self.seguros = {inicio}
        self.con_obra = set()
        self.modelos = 0          # modelos revisados en total (costo de la inferencia)
        self.bitacora = []

    def percibir(self, c) -> bool:
        return any(w in self.obras for w in vecinos(c, self.n))

    def visitar(self, c):
        self.pos = c
        self.visitados.append(c)
        hay = self.percibir(c)
        self.kb.decir(f"{v(c)} <=> ({' | '.join(o(w) for w in vecinos(c, self.n))})")
        self.kb.decir(v(c) if hay else f"~{v(c)}")
        self.bitacora.append(f"visita {c}: {'vibración' if hay else 'nada'}")
        self.deducir()

    def deducir(self):
        """Pregunta por cada cruce vecino de lo visitado que todavía no se clasificó."""
        frontera = {w for c in self.visitados for w in vecinos(c, self.n)} - self.seguros - self.con_obra
        kb = self.kb.como_una()
        for c in sorted(frontera):
            r = consecuencia(kb, f"~{o(c)}")
            self.modelos += r.modelos
            if r.resultado:
                self.seguros.add(c)
                self.bitacora.append(f"  deduce: {c} es seguro")
                continue
            r = consecuencia(kb, o(c))
            self.modelos += r.modelos
            if r.resultado:
                self.con_obra.add(c)
                self.bitacora.append(f"  deduce: hay obra en {c}")

    def explorar(self):
        """Visita cruces seguros mientras haya alguno sin visitar (el más cercano primero)."""
        self.visitar(self.pos)
        while True:
            pendientes = sorted(self.seguros - set(self.visitados),
                                key=lambda c: (abs(c[0] - self.pos[0]) + abs(c[1] - self.pos[1]), c))
            if not pendientes:
                break
            self.visitar(pendientes[0])
        return self

    def desconocidos(self):
        todos = {(x, y) for x in range(self.n) for y in range(self.n)}
        return todos - self.seguros - self.con_obra

    def dibujar(self) -> str:
        """S seguro visitado, s seguro sin visitar, O obra deducida, ? sin saber."""
        filas = []
        for y in range(self.n):
            fila = []
            for x in range(self.n):
                c = (x, y)
                if c in self.con_obra:
                    fila.append("O")
                elif c in self.visitados:
                    fila.append("S")
                elif c in self.seguros:
                    fila.append("s")
                else:
                    fila.append("?")
            filas.append(" ".join(fila))
        return "\n".join(filas)
