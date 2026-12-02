"""El mundo de bloques (capítulo 13), escrito en PDDL simplificado.

El problema es la «anomalía de Sussman» (1973): C está sobre A; la meta es A sobre B y B sobre C.
Si se persigue una meta y luego la otra, la segunda deshace la primera; el plan óptimo tiene
3 acciones: bajar C a la mesa, poner B sobre C y poner A sobre B.
"""
from .strips import leer_dominio

DOMINIO_BLOQUES = """
OBJETOS bloque: A B C
OBJETOS lugar: A B C Mesa

# Mover el bloque ?b, que está sobre ?x (un bloque o la mesa), encima del bloque ?y.
ACCION Mover(?b:bloque, ?x:lugar, ?y:bloque)
  PRE    Sobre(?b,?x), Libre(?b), Libre(?y)
  EFECTO Sobre(?b,?y), Libre(?x), -Sobre(?b,?x), -Libre(?y)

# Bajar el bloque ?b, que está sobre el bloque ?x, a la mesa (en la mesa siempre hay lugar).
ACCION BajarAMesa(?b:bloque, ?x:bloque)
  PRE    Sobre(?b,?x), Libre(?b)
  EFECTO Sobre(?b,Mesa), Libre(?x), -Sobre(?b,?x)

INICIO Sobre(C,A), Sobre(A,Mesa), Sobre(B,Mesa), Libre(B), Libre(C)
META   Sobre(A,B), Sobre(B,C)
"""


def sussman():
    return leer_dominio(DOMINIO_BLOQUES)
