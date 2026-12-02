"""La ciudad de R-1: cargar el mapa canónico, pedir sucesores y costos, y dibujarlo en la terminal.

El mapa vive en ciudad.json (al lado de este archivo). Es una cuadrícula de cruces unidos
por calles de doble sentido. Cada cruce se escribe como una tupla (x, y):

    x = columna, de 0 (oeste) a ancho-1 (este)
    y = fila,    de 0 (norte) a alto-1 (sur)

Uso desde la terminal (en la carpeta iacl-ejemplo):

    python -m mundo.ciudad              dibuja el mapa
    python -m mundo.ciudad --resumen    además lista los puntos y las calles cerradas

Símbolos del dibujo: @ depósito, R recarga, A-F entregas; entre cruces, el costo de la calle
o X si está cerrada.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

RUTA_MAPA = Path(__file__).resolve().parent / "ciudad.json"

# Orden fijo en que se generan los sucesores: norte, este, sur, oeste.
# Fijarlo hace que todas las búsquedas sean deterministas (mismas cifras en cada corrida).
DIRECCIONES = (("norte", 0, -1), ("este", 1, 0), ("sur", 0, 1), ("oeste", -1, 0))


def clave_calle(a, b):
    """Una calle no tiene sentido: (a, b) y (b, a) son la misma. La clave las ordena."""
    a, b = tuple(a), tuple(b)
    return (a, b) if a <= b else (b, a)


def costo_por_zona(a, b, ancho, alto):
    """La regla con que se pusieron los costos del mapa canónico (también sirve para ampliarlo).

    Se mira el punto medio de la calle y su distancia al centro de la ciudad (distancia de
    Chebyshev, la del rey en el ajedrez), medida en «anillos» de cuadras:
      - el anillo exterior (la avenida de borde y las calles que llegan a ella) cuesta 1;
      - el anillo del medio cuesta 2;
      - el centro, donde hay más tráfico, cuesta 3.
    """
    mx = (a[0] + b[0]) / 2
    my = (a[1] + b[1]) / 2
    cx, cy = (ancho - 1) / 2, (alto - 1) / 2
    d = max(abs(mx - cx), abs(my - cy))
    # Proporciones del mapa de 10 x 10: centro si d <= 1,5; medio si d <= 3,5.
    escala = (max(ancho, alto) - 1) / 9
    if d <= 1.5 * escala:
        return 3
    if d <= 3.5 * escala:
        return 2
    return 1


class Ciudad:
    """El mapa: cruces, calles con costo, calles cerradas y puntos con nombre."""

    def __init__(self, datos: dict):
        self.nombre = datos.get("nombre", "ciudad")
        self.ancho = datos["ancho"]
        self.alto = datos["alto"]
        self.deposito = tuple(datos["deposito"])
        self.recarga = tuple(datos["recarga"]) if datos.get("recarga") else None
        self.entregas = {letra: tuple(p) for letra, p in datos.get("entregas", {}).items()}
        self._costos = {}       # clave_calle -> costo (todas las calles, abiertas y cerradas)
        self.cerradas = set()   # claves de las calles cerradas
        for calle in datos["calles"]:
            k = clave_calle(calle["de"], calle["a"])
            self._costos[k] = calle["costo"]
            if calle.get("cerrada"):
                self.cerradas.add(k)

    # ----- cargar ---------------------------------------------------------------
    @classmethod
    def cargar(cls, ruta=None) -> "Ciudad":
        """Lee ciudad.json (o el archivo que se indique)."""
        ruta = Path(ruta) if ruta else RUTA_MAPA
        with open(ruta, encoding="utf-8") as f:
            return cls(json.load(f))

    def copia(self) -> "Ciudad":
        return Ciudad(self.a_dict())

    def a_dict(self) -> dict:
        """El mismo formato de ciudad.json (sirve para guardar una variante)."""
        return {
            "nombre": self.nombre,
            "ancho": self.ancho,
            "alto": self.alto,
            "deposito": list(self.deposito),
            "recarga": list(self.recarga) if self.recarga else None,
            "entregas": {k: list(v) for k, v in self.entregas.items()},
            "calles": [
                {"de": list(a), "a": list(b), "costo": c, "cerrada": (a, b) in self.cerradas}
                for (a, b), c in sorted(self._costos.items())
            ],
        }

    # ----- consultas ------------------------------------------------------------
    def punto(self, nombre: str):
        """Traduce un nombre a un cruce: 'deposito', 'recarga', una letra A-F o 'x,y'."""
        n = nombre.strip()
        if n.lower() in ("deposito", "depósito", "@"):
            return self.deposito
        if n.lower() in ("recarga", "r"):
            return self.recarga
        if n.upper() in self.entregas:
            return self.entregas[n.upper()]
        x, y = (int(v) for v in n.split(","))
        return (x, y)

    def nombre_de(self, cruce) -> str:
        """El nombre de un cruce si tiene uno (depósito, recarga, A-F); si no, 'x,y'."""
        if cruce == self.deposito:
            return "depósito"
        if cruce == self.recarga:
            return "recarga"
        for letra, p in self.entregas.items():
            if p == cruce:
                return letra
        return f"{cruce[0]},{cruce[1]}"

    def cruces(self):
        return [(x, y) for y in range(self.alto) for x in range(self.ancho)]

    def existe(self, a, b) -> bool:
        return clave_calle(a, b) in self._costos

    def abierta(self, a, b) -> bool:
        k = clave_calle(a, b)
        return k in self._costos and k not in self.cerradas

    def costo(self, a, b) -> int:
        """Costo de la calle entre dos cruces vecinos (minutos de recorrido)."""
        return self._costos[clave_calle(a, b)]

    def sucesores(self, cruce):
        """Lista de (dirección, cruce vecino, costo) por las calles abiertas, en orden N, E, S, O."""
        x, y = cruce
        salida = []
        for nombre, dx, dy in DIRECCIONES:
            vecino = (x + dx, y + dy)
            if self.abierta(cruce, vecino):
                salida.append((nombre, vecino, self.costo(cruce, vecino)))
        return salida

    def calles(self, incluir_cerradas=False):
        """Lista de (a, b, costo) de las calles abiertas (o de todas)."""
        return [(a, b, c) for (a, b), c in sorted(self._costos.items())
                if incluir_cerradas or (a, b) not in self.cerradas]

    def costo_minimo(self) -> int:
        """El costo de la calle más barata: hace admisible la heurística Manhattan."""
        return min(c for _, _, c in self.calles())

    # ----- cambios (para variantes y replanificación) ----------------------------
    def cerrar(self, a, b) -> "Ciudad":
        """Devuelve una copia con la calle a-b cerrada (no cambia el mapa original)."""
        nueva = self.copia()
        k = clave_calle(a, b)
        if k not in nueva._costos:
            raise ValueError(f"no hay calle entre {a} y {b}")
        nueva.cerradas.add(k)
        return nueva

    def abrir(self, a, b) -> "Ciudad":
        nueva = self.copia()
        nueva.cerradas.discard(clave_calle(a, b))
        return nueva

    # ----- dibujo ---------------------------------------------------------------
    def dibujar(self, ruta=None, marcas=None) -> str:
        """Dibuja el mapa en ASCII.

        Cruces: @ depósito, R recarga, A-F entregas, '.' los demás, '*' los de la ruta.
        Calles: el número es el costo; 'X' es una calle cerrada; '#' marca las calles de la ruta.
        marcas: diccionario opcional {cruce: carácter} que se dibuja encima.
        """
        ruta = list(ruta or [])
        en_ruta = set(ruta)
        calles_ruta = {clave_calle(ruta[i], ruta[i + 1]) for i in range(len(ruta) - 1)}
        marcas = marcas or {}

        def simbolo(c):
            if c in marcas:
                return marcas[c]
            if c == self.deposito:
                return "@"
            if c == self.recarga:
                return "R"
            n = self.nombre_de(c)
            if len(n) == 1:
                return n
            return "*" if c in en_ruta else "."

        def tramo(a, b):
            k = clave_calle(a, b)
            if k not in self._costos:
                return " "
            if k in self.cerradas:
                return "X"
            if k in calles_ruta:
                return "#"
            return str(self._costos[k])

        lineas = ["    " + "   ".join(str(x) for x in range(self.ancho))]
        for y in range(self.alto):
            fila = f"{y:>2}  "
            for x in range(self.ancho):
                fila += simbolo((x, y))
                if x < self.ancho - 1:
                    fila += "-" + tramo((x, y), (x + 1, y)) + "-"
            lineas.append(fila.rstrip())
            if y < self.alto - 1:
                fila = "    "
                for x in range(self.ancho):
                    fila += tramo((x, y), (x, y + 1))
                    if x < self.ancho - 1:
                        fila += "   "
                lineas.append(fila.rstrip())
        return "\n".join(lineas)


def ciudad_ampliada(n: int, base: Ciudad | None = None) -> Ciudad:
    """Variante derivada del mapa canónico: una cuadrícula n x n con la misma regla de costos.

    El depósito sigue en la esquina noroeste; las entregas y la recarga se escalan a la nueva
    cuadrícula; no hay calles cerradas (así el tamaño es lo único que cambia). Sirve para ver
    cómo crecen el tiempo y la memoria de cada búsqueda.
    """
    base = base or Ciudad.cargar()

    def escalar(p):
        return (round(p[0] * (n - 1) / (base.ancho - 1)), round(p[1] * (n - 1) / (base.alto - 1)))

    calles = []
    for y in range(n):
        for x in range(n):
            for b in ((x + 1, y), (x, y + 1)):
                if b[0] < n and b[1] < n:
                    calles.append({"de": [x, y], "a": list(b), "costo": costo_por_zona((x, y), b, n, n)})
    return Ciudad({
        "nombre": f"variante ampliada {n} x {n}",
        "ancho": n, "alto": n,
        "deposito": [0, 0],
        "recarga": list(escalar(base.recarga)),
        "entregas": {k: list(escalar(v)) for k, v in base.entregas.items()},
        "calles": calles,
    })


def preparar_terminal():
    """Lee y escribe en UTF-8 (tildes y eñes) también en Windows."""
    for flujo in (sys.stdin, sys.stdout, sys.stderr):
        try:
            flujo.reconfigure(encoding="utf-8")
        except Exception:        # flujos sin reconfigure (pruebas, salidas redirigidas): se dejan como están
            pass


def main(argv=None):
    preparar_terminal()
    p = argparse.ArgumentParser(description="Dibuja la ciudad de R-1.")
    p.add_argument("--resumen", action="store_true", help="lista puntos y calles cerradas")
    a = p.parse_args(argv)
    c = Ciudad.cargar()
    print(f"{c.nombre}: {c.ancho} x {c.alto} cruces, {len(c.calles(True))} calles "
          f"({len(c.cerradas)} cerradas)\n")
    print(c.dibujar())
    if a.resumen:
        print("\nDepósito:", c.deposito, "  Recarga:", c.recarga)
        for letra, pto in c.entregas.items():
            print(f"Entrega {letra}: {pto}")
        print("Calles cerradas:", ", ".join(f"{a}-{b}" for a, b in sorted(c.cerradas)))


if __name__ == "__main__":
    main()
