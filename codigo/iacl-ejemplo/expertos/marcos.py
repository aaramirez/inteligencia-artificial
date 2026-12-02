"""Marcos (frames) con herencia y valores por defecto (capítulo 10).

Una red semántica de vehículos de reparto: cada marco tiene un padre (relación «es un») y
ranuras propias. Para saber el valor de una ranura se busca en el marco y, si no está, se sube
por la cadena de padres: el valor más cercano gana. Así una excepción (un valor propio) bloquea
el valor por defecto heredado.
"""
from __future__ import annotations


class Red:
    def __init__(self):
        self.padre = {}       # marco -> marco padre
        self.ranuras = {}     # marco -> {ranura: valor}

    def marco(self, nombre, es_un=None, **ranuras):
        self.padre[nombre] = es_un
        self.ranuras[nombre] = dict(ranuras)
        return self

    def valor(self, marco, ranura):
        """Devuelve (valor, marco de donde salió) o (None, None) si nadie lo define."""
        m = marco
        while m is not None:
            if ranura in self.ranuras.get(m, {}):
                return self.ranuras[m][ranura], m
            m = self.padre.get(m)
        return None, None

    def cadena(self, marco):
        """Los marcos desde `marco` hasta la raíz."""
        salida = []
        while marco is not None:
            salida.append(marco)
            marco = self.padre.get(marco)
        return salida


def red_de_reparto() -> Red:
    """La red del laboratorio: vehículos de Reparto Ejemplo, con R-1 y el rival Veloz."""
    r = Red()
    r.marco("vehiculo", None, tiene_ruedas=True, necesita_conductor=True, energia="combustible")
    r.marco("vehiculo_de_reparto", "vehiculo", lleva_paquetes=True, carga_maxima_kg=500)
    r.marco("bicicleta_de_reparto", "vehiculo_de_reparto", energia="pedales", carga_maxima_kg=30)
    r.marco("robot_de_reparto", "vehiculo_de_reparto", necesita_conductor=False, energia="batería",
            carga_maxima_kg=40, velocidad_max_kmh=12)
    r.marco("R-1", "robot_de_reparto", empresa="Reparto Ejemplo")
    r.marco("Veloz", "robot_de_reparto", empresa="otra empresa", velocidad_max_kmh=15)
    r.marco("dron_de_reparto", "vehiculo_de_reparto", tiene_ruedas=False, necesita_conductor=False,
            energia="batería", carga_maxima_kg=5)
    return r
