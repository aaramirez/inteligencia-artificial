"""Utilidad esperada y valor de la información (capítulo 12).

La decisión de R-1: llevar el paquete a C, en el centro de la ciudad, por una de dos rutas.

    ruta            sin lluvia   con lluvia
    directa         15 min       45 min     (15 es la ruta más barata del mapa canónico; con
                                             lluvia el centro se anega y se triplica)
    soportales      25 min       25 min     (calles cubiertas: más larga, pero la lluvia no la frena)

P(lluvia) = 0,20, la misma de la red bayesiana del capítulo 11.

Utilidad: por defecto neutral al riesgo, u(t) = −t (minutos). Con aversión al riesgo,
u(t) = −e^(t/τ): los retrasos largos pesan mucho más que su duración (τ chico = más aversión).

Valor de la información (VPI): cuánto mejora la utilidad esperada si antes de decidir se
observa algo. Nunca es negativo; es cero si lo observado no cambiaría la decisión.
Referencia: Russell y Norvig, AIMA 4.ª ed., cap. 16.
"""
from __future__ import annotations

import math
from dataclasses import dataclass, field

P_LLUVIA = 0.20
TIEMPOS = {
    "directa": {"lluvia": 45, "seco": 15},
    "soportales": {"lluvia": 25, "seco": 25},
}


def neutral(t):
    return -t


def aversa(tau=10.0):
    def u(t):
        return -math.exp(t / tau)
    u.__name__ = f"aversa(τ={tau:g})"
    return u


@dataclass
class Decision:
    tiempos: dict = field(default_factory=lambda: {k: dict(v) for k, v in TIEMPOS.items()})
    p_lluvia: float = P_LLUVIA
    utilidad: object = neutral

    def utilidad_esperada(self, accion, p_lluvia=None) -> float:
        p = self.p_lluvia if p_lluvia is None else p_lluvia
        t = self.tiempos[accion]
        return p * self.utilidad(t["lluvia"]) + (1 - p) * self.utilidad(t["seco"])

    def mejor(self, p_lluvia=None):
        """(acción que maximiza la utilidad esperada, esa utilidad esperada)."""
        return max(((a, self.utilidad_esperada(a, p_lluvia)) for a in self.tiempos), key=lambda x: x[1])

    def tiempo_esperado(self, accion, p_lluvia=None) -> float:
        p = self.p_lluvia if p_lluvia is None else p_lluvia
        t = self.tiempos[accion]
        return p * t["lluvia"] + (1 - p) * t["seco"]

    # ----- valor de la información ----------------------------------------------
    def vpi_perfecta(self) -> float:
        """Saber con certeza si va a llover antes de elegir la ruta."""
        _, sin_info = self.mejor()
        con_info = (self.p_lluvia * self.mejor(1.0)[1] + (1 - self.p_lluvia) * self.mejor(0.0)[1])
        return con_info - sin_info

    def pronostico(self, sensibilidad=0.8, especificidad=0.9):
        """Un pronóstico imperfecto: acierta la lluvia con P = sensibilidad y el seco con P = especificidad.

        Devuelve un dict por cada pronóstico posible con su probabilidad, la P(lluvia) a posteriori
        (regla de Bayes) y la mejor ruta si se recibe ese pronóstico, más el VPI del pronóstico.
        """
        p = self.p_lluvia
        p_dice_lluvia = p * sensibilidad + (1 - p) * (1 - especificidad)
        casos = {
            "dice lluvia": (p_dice_lluvia, p * sensibilidad / p_dice_lluvia),
            "dice seco": (1 - p_dice_lluvia, p * (1 - sensibilidad) / (1 - p_dice_lluvia)),
        }
        salida, con_info = {}, 0.0
        for nombre, (pr, posterior) in casos.items():
            accion, ue = self.mejor(posterior)
            salida[nombre] = {"probabilidad": pr, "p_lluvia": posterior, "ruta": accion, "ue": ue}
            con_info += pr * ue
        salida["vpi"] = con_info - self.mejor()[1]
        return salida

    def umbral(self):
        """La P(lluvia) a partir de la cual conviene cambiar de ruta (búsqueda por bisección)."""
        a0 = self.mejor(0.0)[0]
        lo, hi = 0.0, 1.0
        if self.mejor(1.0)[0] == a0:
            return None
        for _ in range(60):
            mid = (lo + hi) / 2
            if self.mejor(mid)[0] == a0:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2
