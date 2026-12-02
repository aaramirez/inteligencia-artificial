"""Agentes lógicos: lógica proposicional (capítulo 08) y de primer orden (capítulo 09)."""
from .primer_orden import BaseDePrimerOrden, leer_termino, mgu, unificar
from .proposicional import BaseDeConocimiento, BaseHorn, consecuencia, leer

__all__ = ["BaseDePrimerOrden", "leer_termino", "mgu", "unificar", "BaseDeConocimiento", "BaseHorn", "consecuencia",
           "leer"]
