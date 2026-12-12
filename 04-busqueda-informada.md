---
titulo: "Búsqueda informada: A* y heurísticas"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 04 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Búsqueda informada: A* y heurísticas

*La búsqueda de costo uniforme encuentra la mejor ruta de R-1, pero explora hacia todos lados, también hacia donde no está la entrega. Basta una pista sobre la dirección de la meta para concentrar el esfuerzo. Este capítulo presenta la búsqueda voraz, A* y sus variantes, explica por qué A* no pierde la ruta óptima si la pista nunca exagera y enseña a inventar buenas pistas.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html.

## La función de evaluación: costo hecho más costo estimado

En el capítulo 3, Inés Calderón eligió la búsqueda de costo uniforme para R-1: encuentra la ruta de menos minutos. El equipo de sistemas le hizo notar el problema: para ir del depósito a la entrega C, en el centro, el algoritmo expande 52 de los 100 cruces, muchos de ellos al sur y al oeste, donde C no está. El robot sabe dónde queda C (tiene sus coordenadas), pero la búsqueda no usa ese dato.

> **Imagínalo así.** Si buscas una dirección en una ciudad desconocida pero ves a lo lejos la torre del reloj que está al lado, no recorres el barrio en círculos cada vez más grandes: caminas hacia la torre y solo te desvías cuando una calle no sigue. La torre no te da la ruta, porque puede haber una obra en el medio, pero te da una estimación de cuánto falta. Esa estimación es una heurística.

Una **heurística** (*heuristic*) es una función h(n) que estima el costo del camino más barato desde el estado del nodo n hasta una meta. Es conocimiento del problema que no está en la formulación del capítulo 2: no lo dan ni las acciones ni la prueba de meta, lo pone quien diseña el agente. En la ciudad de R-1 hay una heurística natural: la **distancia Manhattan** (*Manhattan distance*), el número de cuadras en x más el número de cuadras en y, como si no hubiera calles cerradas. Desde el depósito (0, 0) hasta C (5, 4) son 5 + 4 = 9 cuadras. Como ninguna calle cuesta menos de 1 minuto, el viaje no puede durar menos de 9 minutos.

La **búsqueda primero el mejor** (*best-first search*) es la familia que ordena la frontera por una **función de evaluación** (*evaluation function*) f(n) y saca siempre el nodo de menor f. La búsqueda de costo uniforme del capítulo 3 es el caso f(n) = g(n), el costo hecho. Cambiando f se obtienen las demás:

- f(n) = g(n): costo uniforme. Mira solo lo que ya gastó.
- f(n) = h(n): búsqueda voraz. Mira solo lo que estima que falta.
- f(n) = g(n) + h(n): A*. Mira las dos cosas: **f es el costo estimado de la solución más barata que pasa por n**.

*Diagrama: **Lo hecho más lo que falta.** Un nodo n en el camino del depósito a C. A la izquierda de n, el tramo ya recorrido, con su costo g(n), que se conoce con exactitud porque se sumó calle por calle. A la derecha, el tramo que falta, con su costo h(n), que solo se estima: la línea punteada es la distancia Manhattan, que atraviesa la calle cerrada como si no existiera. Abajo, las tres funciones de evaluación de la familia primero el mejor, cada una con la parte del camino que mira.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html#04-diagrama-1))

En el código de ejemplo, las tres comparten el mismo esqueleto, `primero_el_mejor(problema, f, nombre)`, en `busqueda/algoritmos.py`. Lo único que cambia es la función f que se le pasa. Es la idea del capítulo 3 llevada al extremo: la estrategia es el orden de la frontera.

## Búsqueda voraz: rápida y miope

La **búsqueda voraz primero el mejor** (*greedy best-first search*) expande siempre el nodo que parece más cerca de la meta, el de menor h. En la ciudad, el robot va derecho hacia la entrega y solo se desvía cuando choca con algo. Es rapidísima: del depósito a C expande 9 cruces, uno por cuadra, contra 52 del costo uniforme.

El problema es que no mira lo que ya gastó. Del depósito a C, su ruta de 9 cuadras cruza el centro y cuesta 18 minutos; la óptima cuesta 15. Hacia E, cuesta 32 minutos contra 19. La voraz es miope: elige lo que parece acercarla sin preguntarse cuánto le costó llegar ahí. Tampoco es completa en su versión en árbol: si una calle cerrada obliga a alejarse, puede oscilar entre dos cruces que parecen igual de cerca. En su versión en grafo, con la tabla de alcanzados, sí es completa en espacios finitos, y su complejidad en el peor caso es la de la profundidad, O(b^m), aunque con una buena heurística suele ser mucho menor.

*Diagrama: **Voraz contra A* del depósito a E.** Dos mapas de la ciudad con los cruces expandidos sombreados. A la izquierda, la búsqueda voraz: 17 expansiones en un corredor que apunta derecho a E y una ruta de 32 minutos que cruza el centro. A la derecha, A* con la distancia Manhattan: 53 expansiones, que se extienden hacia las avenidas del borde porque A* tiene en cuenta lo que cuesta cada calle, y la ruta óptima de 19 minutos. El costo uniforme, sin heurística, habría expandido 79.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html#04-diagrama-2))

## A*: por qué con una heurística admisible encuentra la ruta óptima

El algoritmo A* (se lee «A estrella», *A-star*) ordena la frontera por f(n) = g(n) + h(n). Lo publicaron en 1968 Peter Hart, Nils Nilsson y Bertram Raphael, del Instituto de Investigación de Stanford (SRI), para guiar al robot Shakey por sus habitaciones. Más de medio siglo después sigue siendo el algoritmo estándar para buscar caminos.

A* hace un equilibrio entre las dos anteriores. Del costo uniforme hereda que no se olvida de lo gastado; de la voraz, que prefiere los nodos que apuntan a la meta. En la ciudad de R-1, del depósito a C expande 29 cruces (contra 52 del costo uniforme) y devuelve la ruta óptima de 15 minutos; hacia E, 53 contra 79, con la ruta de 19.

¿Por qué es óptima? La clave es una condición sobre la heurística. Una heurística es **admisible** (*admissible*) si nunca sobrestima: para todo nodo, h(n) es menor o igual que el costo real más barato desde n hasta una meta. La distancia Manhattan multiplicada por el costo mínimo de una calle (1 minuto) es admisible, porque cualquier ruta real recorre al menos esas cuadras y cada una cuesta al menos 1.

*Diagrama: **Por qué A* no se queda con una ruta mala.** Supón que A* está por sacar de la frontera la meta G₂, alcanzada por un camino caro, con costo g(G₂) mayor que el óptimo C*. Mientras tanto, en la frontera hay algún nodo n del camino óptimo (siempre lo hay, hasta que se saca la meta óptima). Como h es admisible, f(n) = g(n) + h(n) ≤ C*. Y en la meta h vale 0, así que f(G₂) = g(G₂) > C*. Entonces f(n) < f(G₂) y A* saca antes a n: la meta cara nunca sale primero. La figura dibuja los dos caminos y la desigualdad, paso a paso.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html#04-diagrama-3))

La demostración, en palabras: supón que A* va a devolver una meta G₂ con un costo mayor que el óptimo C*. Mientras la meta óptima no salió, en la frontera hay algún nodo n de un camino óptimo. Como la heurística es admisible, f(n) ≤ C* < g(G₂) = f(G₂). Pero A* saca siempre el de menor f, así que habría sacado a n antes que a G₂. Contradicción. Con una heurística admisible, A* en su versión en árbol es **óptimo en costo**.

Hay más. A* no expande ningún nodo con f(n) > C*: todo lo que expande está dentro del «contorno» de costo estimado C*. Y entre los algoritmos que extienden caminos desde el inicio y usan la misma heurística, A* es **óptimamente eficiente** (*optimally efficient*): ninguno puede garantizar la solución óptima expandiendo menos nodos, salvo por cómo desempata entre nodos con f igual a C*. Esa es la razón de su larga vida: no hay mucho más que ganar sin cambiar la heurística.

> **Laboratorio interactivo: A* paso a paso: dibuja paredes y mira g, h y f**
>
> Avanza A* paso a paso del depósito a la entrega que elijas. Cada cruce de la frontera muestra su f, y la tabla lista los primeros de la frontera con sus valores g, h y f: el de menor f es el próximo en salir. Toca una calle para cerrarla o abrirla y mira cómo A* rodea el obstáculo.
>
> h es la distancia Manhattan: cuadras en x más cuadras en y hasta la meta, como si no hubiera calles cerradas.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html#04-lab-1

## Admisibilidad y consistencia

La admisibilidad basta para la versión en árbol. Para la versión en grafo, la que guarda la tabla de alcanzados, conviene una condición un poco más fuerte. Una heurística es **consistente** (*consistent*), o **monótona** (*monotone*), si para cada nodo n y cada sucesor n′ alcanzado con una acción de costo c(n, a, n′):

h(n) ≤ c(n, a, n′) + h(n′)

Es la **desigualdad triangular** (*triangle inequality*): la estimación desde n no puede ser mayor que dar un paso y estimar desde ahí. La distancia Manhattan en la ciudad es consistente: un paso cambia la distancia Manhattan en 1 como máximo y cuesta al menos 1 minuto.

Toda heurística consistente es admisible (se demuestra sumando la desigualdad a lo largo de un camino a la meta), pero no al revés. La consistencia tiene una consecuencia práctica: los valores de f nunca bajan a lo largo de un camino, así que la primera vez que A* saca un estado de la frontera ya llegó a él por el camino más barato y nunca tendrá que volver a abrirlo. Con una heurística admisible pero inconsistente, A* en grafo sigue siendo óptimo si se permite reabrir estados (como hace el código de ejemplo, que vuelve a meter un estado en la frontera cuando lo alcanza por un camino más barato), pero puede trabajar de más.

*Diagrama: **Admisible y consistente, en un triángulo.** A la izquierda, la desigualdad triangular: el nodo n, su sucesor n′ y la meta G, con h(n), el costo del paso c(n, n′) y h(n′); la heurística es consistente si el lado h(n) no es más largo que los otros dos juntos. A la derecha, una heurística admisible pero inconsistente: estima 6 desde n y 1 desde n′, con un paso de costo 2, así que f baja de 6 a 3 al avanzar. Abajo, la relación entre las dos propiedades: toda consistente es admisible, no toda admisible es consistente.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html#04-diagrama-4))

¿Qué pasa si la heurística no es admisible? A* deja de garantizar la ruta óptima, pero puede ir mucho más rápido. Es lo que hace la **A* ponderada** (*weighted A**), propuesta por Ira Pohl en 1970: f(n) = g(n) + w·h(n), con w > 1. Inflar la heurística hace que A* se parezca a la voraz. Si h es admisible, la ruta que devuelve cuesta como mucho w veces la óptima. En la ciudad, del depósito a E, con w = 2 expande 18 cruces (en lugar de 53) y devuelve una ruta de 25 minutos (en lugar de 19), dentro de la cota de 2 × 19 = 38. Con w = 0, f = g y A* es el costo uniforme.

> **Laboratorio interactivo: Mueve el peso de la heurística de 0 a 5**
>
> Mueve el peso w de la heurística en f = g + w·h y mira el mapa: con w = 0 es el costo uniforme, con w = 1 es A* y con pesos mayores se parece a la búsqueda voraz. El gráfico compara, para todos los pesos, los nodos expandidos con el costo de la ruta encontrada, y marca la cota w veces el óptimo.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html#04-lab-2

### Práctica (en el navegador): Compara heurísticas y pesos en PathFinding.js

Vas a usar PathFinding.js, una demostración pública que corre en el navegador sin registro, para ver A*, la voraz y el algoritmo de Dijkstra sobre una cuadrícula en la que tú dibujas las paredes.

1. Abre [qiao.github.io/PathFinding.js/visual](https://qiao.github.io/PathFinding.js/visual/).
2. Arrastra con el ratón sobre la cuadrícula para dibujar una pared larga entre el punto verde (inicio) y el rojo (meta), con un hueco en un extremo.
3. En el panel de la derecha elige «A*» con la heurística «Manhattan», sin diagonales, y pulsa «Start Search». Anota el largo del camino («length») y las operaciones que informa abajo a la izquierda.
4. Repite con «Dijkstra» y con «Best-First-Search» (la voraz). Después vuelve a A* y sube el campo «Weight» a 3.

**Qué observar:** Dijkstra (el costo uniforme del capítulo 3) pinta una mancha casi circular alrededor del inicio; A* con Manhattan pinta mucho menos, concentrado hacia la meta, y encuentra un camino del mismo largo; la voraz pinta todavía menos, pero con una pared en forma de U puede devolver un camino más largo. Con «Weight» 3, A* se vuelve casi tan rápida como la voraz y su camino puede alargarse un poco: es la A* ponderada. En esta cuadrícula todos los pasos cuestan 1, como en el 8-*puzzle*; en la ciudad de R-1 las calles cuestan distinto y las diferencias son mayores.

## Inventar heurísticas: problemas relajados, distancia Manhattan y bases de datos de patrones

¿De dónde salen las heurísticas admisibles? La receta más general es resolver un **problema relajado** (*relaxed problem*): una versión del problema con menos restricciones sobre las acciones. Quitar restricciones solo agrega caminos, así que el costo óptimo del problema relajado nunca es mayor que el del original: es una heurística admisible por construcción, y además consistente.

En la ciudad de R-1, si se quita la restricción «las calles cerradas no se pueden usar» y se hace que todas las calles cuesten el mínimo, 1 minuto, el costo óptimo es la distancia Manhattan. En el 8-*puzzle*, la regla es «una ficha se mueve a una casilla vecina si esa casilla es el hueco». Quitando partes de la regla salen dos heurísticas clásicas:

- Si una ficha puede moverse a **cualquier casilla**, cada ficha fuera de lugar necesita exactamente un movimiento: h₁ = **número de fichas fuera de lugar** (*misplaced tiles*).
- Si una ficha puede moverse a **una casilla vecina, aunque esté ocupada**, cada ficha necesita tantos movimientos como su distancia Manhattan a su lugar: h₂ = **suma de las distancias Manhattan** de las fichas.

*Diagrama: **Heurísticas que salen de relajar el problema.** Arriba, un estado del 8-puzzle y la meta. En el medio, la regla del juego y las dos maneras de relajarla, cada una con su heurística: quitar «a una vecina» y «solo al hueco» da h₁, las fichas fuera de lugar; quitar solo «al hueco» da h₂, la suma de las distancias Manhattan. Para el estado de la figura, h₁ = 6 y h₂ = 14, y la solución óptima tiene 20 movimientos: las dos se quedan cortas, como debe ser. Abajo, la misma idea en la ciudad: quitar las calles cerradas y los costos distintos da la distancia Manhattan entre cruces.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html#04-diagrama-5))

Las dos son admisibles, pero h₂ es mejor: para todo estado, h₂(n) ≥ h₁(n), porque cada ficha fuera de lugar está al menos a distancia 1. Se dice que h₂ **domina** (*dominates*) a h₁. Con dos heurísticas admisibles, la que domina nunca expande más nodos: A* expande todo nodo con f(n) < C*, es decir, con h(n) < C* − g(n), y una h más grande deja menos nodos debajo de ese umbral. La regla práctica: entre heurísticas admisibles, la más alta es la mejor, siempre que no cueste demasiado calcularla. Y si hay varias admisibles sin que ninguna domine, h(n) = máx(h₁(n), h₂(n), …) es admisible y domina a todas.

Las cifras del código de ejemplo, con A* sobre 20 instancias del 8-*puzzle* por cada profundidad de solución:

| Profundidad de la solución | Sin heurística (h = 0) | Fichas fuera de lugar (h₁) | Distancia Manhattan (h₂) |
|---|---|---|---|
| 8 | 222 | 17 | 11 |
| 14 | 4.164 | 251 | 68 |
| 20 | 46.156 | 3.258 | 383 |
| 24 | 131.657 | 18.573 | 1.863 |

Con soluciones de 24 movimientos, la distancia Manhattan expande unas 70 veces menos nodos que no usar heurística y unas 10 veces menos que las fichas fuera de lugar. Una heurística mejor no cambia la respuesta (las tres encuentran la solución óptima); cambia cuánto trabajo cuesta.

> **Laboratorio interactivo: 8-puzzle: fichas fuera de lugar contra distancia Manhattan**
>
> Desordena el tablero (o mueve tú las fichas tocándolas) y resuélvelo con A* usando cada heurística. Compara cuántos estados expande cada una para encontrar la misma solución óptima, y mira la solución paso a paso.
>
> Sin heurística (h = 0), A* es el costo uniforme; se corta a las 200.000 expansiones.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html#04-lab-3

Para problemas más grandes se usan **bases de datos de patrones** (*pattern databases*), propuestas por Joseph Culberson y Jonathan Schaeffer en 1996. La idea: elegir un subconjunto de las piezas (un «patrón», por ejemplo las fichas 1 a 4 del 15-*puzzle*), resolver exactamente, con una búsqueda en anchura hacia atrás desde la meta, el problema de colocar solo esas piezas ignorando las demás, y guardar en una tabla el costo para cada posición del patrón. Durante la búsqueda, h es una consulta a la tabla. Combinando varias bases de datos con patrones disjuntos, de modo que sus costos se puedan sumar sin dejar de ser admisibles, Korf y sus colaboradores resolvieron de forma óptima instancias aleatorias del 24-*puzzle*, y Korf, en 1997, las primeras configuraciones aleatorias del cubo de Rubik.

### Práctica (en la terminal): A*, voraz e IDA* en la ciudad y en el 8-puzzle

Vas a comparar con el código de ejemplo las búsquedas informadas en la ciudad y las dos heurísticas del 8-*puzzle*. En la carpeta `iacl-ejemplo`, con el entorno activado:

```
# Windows
python -m busqueda --todos --hasta C
python -m busqueda --algoritmo voraz --hasta E
python -m busqueda --algoritmo a_estrella --hasta E

# macOS y Linux
python3 -m busqueda --todos --hasta C
python3 -m busqueda --algoritmo voraz --hasta E
python3 -m busqueda --algoritmo a_estrella --hasta E
```

1. En la tabla de C, compara costo uniforme, voraz, A* e IDA*: costo, expandidos y memoria.
2. Corre la solución del código de ejemplo, `python -m cap04` (en macOS y Linux, `python3 -m cap04`): repite la tabla de la ciudad, la de los pesos de 0 a 5 hacia E y la del 8-*puzzle*.
3. Guarda este programa como `puzzle.py` en `iacl-ejemplo` y córrelo con `python puzzle.py` (en macOS y Linux, `python3 puzzle.py`):

```
"""Las dos heurísticas del 8-puzzle con A* (capítulo 04).

Elige 20 instancias con solución óptima de 20 movimientos y cuenta los nodos que expande A*
con cada heurística. Uso (en la carpeta iacl-ejemplo): python puzzle.py
"""
from busqueda import a_estrella
from busqueda.puzzle8 import Puzzle8, dibujar, instancias, profundidades
from mundo.ciudad import preparar_terminal

preparar_terminal()
dist = profundidades()                       # recorre los 181.440 estados (menos de un segundo)
casos = instancias(20, 20, semilla=0, dist=dist)
print("Una de las instancias:")
print(dibujar(casos[0]))
for h in ("cero", "fuera_de_lugar", "manhattan"):
    resultados = [a_estrella(Puzzle8(s, heuristica=h)) for s in casos]
    expandidos = sum(r.expandidos for r in resultados) / len(resultados)
    pasos = {r.pasos for r in resultados}
    print(f"{h:<15} pasos {pasos}  expandidos en promedio {expandidos:>9,.0f}".replace(",", "."))
```

**Qué observar:** hacia C, A* expande 29 cruces contra 52 del costo uniforme y las dos devuelven 15 minutos; la voraz expande solo 9, pero su ruta cuesta 18. IDA* encuentra los 15 minutos guardando apenas 11 nodos, a cambio de 956 expansiones: repite trabajo en cada iteración. En los dibujos de E, la voraz cruza el centro (32 minutos) y A* rodea por el borde (19). En el 8-*puzzle*, las tres heurísticas encuentran soluciones de exactamente 20 pasos, pero sin heurística A* expande unos 46.000 estados, con las fichas fuera de lugar unos 3.300 y con la distancia Manhattan unos 380.

## Cuando falta memoria: IDA* y búsqueda con memoria acotada

A* tiene el mismo defecto que la anchura: guarda en memoria toda la frontera y la tabla de alcanzados. En la ciudad de R-1 eso no importa, pero en el 15-*puzzle* o en un mapa de un país sí: A* suele quedarse sin memoria mucho antes de quedarse sin tiempo.

La respuesta más usada es IDA* (*iterative deepening A**), de Richard Korf (1985): la profundización iterativa del capítulo 3, pero con un límite sobre f en lugar de sobre la profundidad. Cada iteración es una búsqueda en profundidad que corta las ramas con f mayor que el límite; el límite siguiente es el menor f que se cortó en la iteración anterior. Usa memoria lineal en la profundidad de la solución y, con una heurística admisible, encuentra la solución óptima. Es el método que usó Korf con el 15-*puzzle* y con el cubo de Rubik.

*Diagrama: **IDA*: contornos de f cada vez más amplios.** El mapa muestra tres contornos alrededor del depósito, uno por iteración: en la primera, el límite es h(depósito), la estimación inicial; en cada iteración siguiente, el límite sube al menor f que quedó fuera. La búsqueda en profundidad recorre todo lo que está dentro del contorno y nada más. A la derecha, la memoria: IDA* solo guarda el camino actual (unos pocos nodos), mientras A* guarda todo lo que tocó. Abajo, las cifras hacia E: A* expande 53 nodos y guarda 63; IDA* expande 1.414 y guarda 18.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/04-busqueda-informada.html#04-diagrama-6))

El punto débil de IDA* es el mismo de la profundización iterativa: repite trabajo, y mucho si los costos son variados (cada iteración sube el límite en poco y agrega pocos nodos nuevos) o si hay muchos caminos distintos hacia los mismos estados, como en la ciudad. Por eso existen variantes que usan toda la memoria disponible y la administran: la **búsqueda recursiva primero el mejor** (*recursive best-first search*, RBFS), de Korf (1993), recuerda el mejor f alternativo de cada rama para volver a ella sin repetirla entera; SMA* (*simplified memory-bounded A**), de Stuart Russell (1992), funciona como A* hasta llenar la memoria y entonces olvida el nodo de peor f, guardando su valor en el padre por si hay que regenerarlo.

## Dónde vive A* hoy: navegadores, videojuegos y robots

A* y sus parientes están en más lugares de los que parece.

- **Videojuegos.** Casi todo personaje que camina por un mapa usa alguna versión de A*. Los motores de juegos la integran en sus sistemas de navegación: Unity y Unreal Engine buscan caminos sobre una **malla de navegación** (*navigation mesh*, *navmesh*), una abstracción del escenario en polígonos por donde se puede caminar, con A* sobre el grafo de polígonos. En mapas de cuadrícula se usan variantes como JPS (*Jump Point Search*, 2011), que salta tramos rectos sin expandir cada celda.
- **Navegadores de calles.** Los motores de rutas combinan A* con la búsqueda bidireccional del capítulo 3 y con preprocesamiento. ALT (A*, *landmarks* y desigualdad triangular), publicado en 2005, elige unos pocos cruces de referencia, precalcula las distancias reales a ellos y obtiene heurísticas admisibles mucho mejores que la distancia en línea recta. Motores abiertos como GraphHopper, OSRM y Valhalla documentan estas técnicas.
- **Robots.** Los robots móviles buscan rutas sobre un **mapa de ocupación** (*occupancy grid*), una cuadrícula que marca qué celdas están libres. El sistema de navegación de ROS 2, Nav2, incluye planificadores basados en A* y en Hybrid-A*, una variante para vehículos que no pueden girar en el lugar, usada en el desafío urbano de DARPA de 2007. Cuando el mapa cambia mientras el robot se mueve, se usan versiones incrementales como D* Lite (2002), que reaprovechan la búsqueda anterior en lugar de empezar de cero. Todo esto se desarrolla en [Robótica](https://aaramirez.github.io/robotica/temario.html).
- **Planificación y más allá.** Los planificadores automáticos del capítulo 13 son, por dentro, búsquedas A* o voraces con heurísticas que se calculan solas a partir de la descripción del problema. Y la idea de buscar con una estimación del valor de cada estado reaparece en los juegos (capítulo 6) y en los agentes con modelos de lenguaje del capítulo 14.

> **Un caso real.** Amit Patel, de Red Blob Games, mantiene desde los años noventa una de las referencias más usadas por los programadores de videojuegos para buscar caminos: explica, con demostraciones interactivas, la anchura, Dijkstra, la voraz y A* sobre cuadrículas y mallas, y cómo elegir la heurística según cómo se mueven las unidades (cuatro direcciones, ocho, o cualquier ángulo). Su consejo más repetido coincide con el capítulo: casi nunca hace falta un algoritmo más sofisticado que A*; lo que hace falta es elegir bien el grafo sobre el que se busca (una abstracción del mapa más chica) y una heurística ajustada al costo real de moverse.

> **En la práctica.** **R-1 deja de mirar hacia atrás.** Inés cambió la búsqueda de costo uniforme por A* con la distancia Manhattan. Para el jefe de operaciones nada cambió: las rutas son exactamente las mismas, porque la heurística es admisible. Para el equipo de sistemas, sí: hacia C el robot expande 29 cruces en lugar de 52, y hacia E 53 en lugar de 79. Alguien propuso subir el peso de la heurística a 2 para ahorrar todavía más. Inés hizo la cuenta con el laboratorio: hacia E bajaría a 18 expansiones, pero la ruta pasaría de 19 a 25 minutos. Con el mapa de 100 cruces, la búsqueda tarda milisegundos de todos modos, así que dejaron w = 1: la ruta óptima vale más que unos microsegundos. La próxima pregunta ya no es de rutas: el robot tiene seis entregas y una sola batería, y hay que decidir dónde poner los depósitos. Eso es optimización, el tema del capítulo 5.

## La idea clave

La búsqueda informada ordena la frontera con una función de evaluación que usa conocimiento del problema: una heurística h(n) que estima lo que falta. La voraz (f = h) es rápida y miope; A* (f = g + h) suma lo hecho y lo que falta, y si **h nunca sobrestima el costo real (es admisible), A* encuentra la solución óptima** expandiendo menos nodos que cualquier otro método con la misma información. **Una heurística admisible guía la búsqueda sin hacerle perder la solución óptima.** Las buenas heurísticas salen de relajar el problema (la distancia Manhattan es el costo de un mundo sin calles cerradas), la más alta entre las admisibles es la mejor, y cuando falta memoria IDA* y sus parientes cambian memoria por tiempo.

## Pruébate

### Pruébate

- **¿Qué estima la función f(n) = g(n) + h(n) de A*?**
  Respuesta: El costo de la solución más barata que pasa por n: g(n) es lo que costó llegar a n, que se conoce, y h(n) es lo que se estima que falta hasta la meta.
- **¿Por qué la distancia Manhattan es admisible en la ciudad de R-1?**
  Respuesta: Porque cualquier ruta real recorre al menos esas cuadras en x y en y, y ninguna calle cuesta menos de 1 minuto; las calles cerradas solo pueden alargar el camino. Nunca sobrestima.
- **¿Por qué la búsqueda voraz devuelve rutas caras?**
  Respuesta: Porque elige solo por lo que estima que falta (h) y no tiene en cuenta lo que ya gastó (g): va derecho hacia la meta aunque eso la haga cruzar el centro, donde las calles cuestan 3 minutos.
- **Si h₂ domina a h₁ y las dos son admisibles, ¿cuál conviene usar con A*?**
  Respuesta: h₂: A* expande todo nodo con h(n) < C* − g(n), y una heurística más alta deja menos nodos debajo de ese umbral, así que nunca expande más nodos (salvo empates). Las dos dan la misma solución óptima.
- **¿Qué se gana y qué se pierde con la A* ponderada (w > 1)?**
  Respuesta: Se gana velocidad: expande menos nodos, porque se parece a la voraz. Se pierde la garantía de optimalidad: la ruta puede costar hasta w veces la óptima si h es admisible.
- **¿Qué cambia IDA* respecto de A* y qué paga a cambio?**
  Respuesta: Usa memoria lineal en la profundidad, porque hace búsquedas en profundidad con un límite sobre f, en lugar de guardar toda la frontera. Paga repitiendo trabajo en cada iteración.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la distancia octil (*octile distance*) y cuándo reemplaza a la distancia Manhattan en los videojuegos?
   Pista: busca «octile distance heuristic eight directions».
2. ¿Cómo se combinan varias bases de datos de patrones de forma aditiva sin perder la admisibilidad?
   Pista: busca «additive pattern databases Felner Korf Hanan 2004».
3. ¿Qué es la búsqueda «anytime» y cómo produce primero una ruta rápida y después la va mejorando?
   Pista: busca «Anytime Repairing A* ARA*».
4. ¿Qué es una malla de navegación y cómo se construye a partir de un escenario en 3D?
   Pista: busca «Recast navigation mesh generation».
5. ¿Qué son las jerarquías de contracción y por qué responden consultas de ruta en milisegundos en el mapa de un continente?
   Pista: busca «contraction hierarchies Geisberger 2008».

## Para saber más

### Para saber más

- [Introduction to the A* Algorithm](https://www.redblobgames.com/pathfinding/a-star/introduction.html) · la explicación interactiva de Amit Patel, de la anchura a A*, en inglés
- [Amit's A* Pages](https://theory.stanford.edu/~amitp/GameProgramming/) · las notas de Amit Patel sobre heurísticas, variantes y uso de A* en juegos, en inglés
- [PathFinding.js](https://qiao.github.io/PathFinding.js/visual/) · demostración para comparar A*, voraz y Dijkstra en el navegador, en inglés
- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) · el libro de Russell y Norvig; el capítulo 3 trata la búsqueda informada y las heurísticas, en inglés
- [The Quest for Artificial Intelligence](https://ai.stanford.edu/~nilsson/QAI/qai.pdf) · Nils Nilsson cuenta cómo nació A* en el proyecto Shakey, del que formó parte, en inglés
