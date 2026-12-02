"""Sistemas expertos: motor de reglas de producción con explicación, y marcos con herencia (capítulo 10)."""
from .marcos import Red, red_de_reparto
from .motor import RUTA_REGLAS_R1, Base, Regla, Sistema, combinar

__all__ = ["Red", "red_de_reparto", "RUTA_REGLAS_R1", "Base", "Regla", "Sistema", "combinar"]
