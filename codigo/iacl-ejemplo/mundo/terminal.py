"""Utilidades de salida para las prácticas: UTF-8 en Windows y tablas alineadas."""
from __future__ import annotations

from .ciudad import preparar_terminal

__all__ = ["preparar_terminal", "tabla", "titulo"]


def _texto(v) -> str:
    if isinstance(v, float):
        return f"{v:,.3f}".replace(",", " ") if abs(v) < 1000 else f"{v:,.0f}".replace(",", " ")
    if isinstance(v, int) and not isinstance(v, bool):
        return f"{v:,}".replace(",", " ")
    return str(v)


def tabla(encabezados, filas) -> str:
    """Tabla de texto: la primera columna a la izquierda y las demás a la derecha."""
    filas = [[_texto(v) for v in f] for f in filas]
    anchos = [max(len(str(h)), *(len(f[i]) for f in filas)) if filas else len(str(h))
              for i, h in enumerate(encabezados)]

    def linea(valores):
        partes = [str(v).ljust(anchos[0]) if i == 0 else str(v).rjust(anchos[i]) for i, v in enumerate(valores)]
        return "  ".join(partes).rstrip()

    salida = [linea(encabezados), linea(["-" * a for a in anchos])]
    salida += [linea(f) for f in filas]
    return "\n".join(salida)


def titulo(texto: str) -> str:
    return f"\n{texto}\n{'=' * len(texto)}"
