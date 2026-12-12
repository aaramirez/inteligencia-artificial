---
titulo: "Búsqueda no informada"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 03 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Búsqueda no informada

*R-1 ya tiene su problema bien formulado: 100 cruces, calles con costo y una meta. Ahora tiene que encontrar la ruta sin ninguna pista sobre dónde queda la meta. Este capítulo presenta las estrategias de búsqueda a ciegas (anchura, profundidad, costo uniforme, profundización iterativa y bidireccional) y las compara en lo que importa: si encuentran solución, si es la mejor y cuánto tiempo y memoria gastan.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html.

## El árbol de búsqueda, la frontera y el conjunto de explorados

Inés Calderón tiene la ficha del problema de R-1 (capítulo 2): estados, acciones, prueba de meta y costo. Le falta el algoritmo que, a partir de esa ficha, encuentre una ruta del depósito a la entrega. En este capítulo el robot no sabe nada más: no sabe si la meta queda al este o al sur, ni si está cerca o lejos. Solo puede generar sucesores y preguntar «¿esto es la meta?». Por eso se habla de **búsqueda no informada** (*uninformed search*) o búsqueda a ciegas (*blind search*).

> **Imagínalo así.** Imagina que buscas una dirección en un barrio que no conoces, sin mapa y sin poder preguntar. Puedes recorrer primero todas las esquinas a una cuadra, después todas a dos cuadras, y así; o meterte por una calle y seguir hasta que se acabe, y solo entonces volver a la última esquina con opciones. Llevas una libreta con las esquinas que ya viste y otra con las que sabes que existen pero todavía no visitaste. Cualquier estrategia cabe en esas dos libretas: lo único que cambia es cuál de las esquinas pendientes eliges visitar a continuación.

Todo algoritmo de búsqueda construye un **árbol de búsqueda** (*search tree*). La raíz es el estado inicial. **Expandir** (*expand*) un nodo es generar sus hijos, uno por cada sucesor. Un **nodo** (*node*) del árbol no es lo mismo que un estado: el nodo guarda el estado más cómo se llegó a él (su padre, la acción y el costo acumulado del camino, que se escribe g). El mismo cruce puede aparecer en muchos nodos, uno por cada camino que llega a él; el capítulo 2 mostró que desde el depósito hay más de mil millones de caminos de 18 cuadras a solo 100 cruces.

La pieza central es la **frontera** (*frontier*): los nodos generados que todavía no se expandieron. El algoritmo genérico es un bucle de cuatro pasos:

1. Si la frontera está vacía, no hay solución.
2. Saca un nodo de la frontera.
3. Si su estado es la meta, devuelve el camino hasta él.
4. Si no, expándelo y agrega sus hijos a la frontera. Vuelve al paso 1.

Si no se hace nada más, el algoritmo trabaja sobre el árbol completo y puede pasar infinitas veces por los mismos cruces: ir de (0, 0) a (1, 0), volver a (0, 0), ir otra vez... Hay dos remedios. La **búsqueda en grafo** (*graph search*) guarda una tabla de **alcanzados** o **explorados** (*reached*, *explored*), los estados que ya se vieron, y no vuelve a meter en la frontera un estado conocido, salvo que llegue por un camino más barato. La **búsqueda en árbol** (*tree-like search*) no guarda esa tabla, para ahorrar memoria, y como mucho evita ciclos dentro del camino actual mirando los antecesores del nodo.

*Diagrama: **Árbol de búsqueda, frontera y explorados.** A la izquierda, una esquina del mapa de R-1 alrededor del depósito. A la derecha, el árbol de búsqueda después de tres expansiones: los nodos morados ya se expandieron (explorados), los de borde ámbar están en la frontera esperando su turno y los grises todavía no se generaron. Cada nodo lleva su cruce y su costo acumulado g. Los nodos tachados son estados repetidos: (0, 0) otra vez, alcanzado desde (1, 0), y (1, 1) alcanzado por segunda vez desde (0, 1), por un camino que no es más barato. La búsqueda en grafo los descarta porque ya los conoce; la búsqueda en árbol los volvería a meter.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html#03-diagrama-1))

*Diagrama: **El bucle de búsqueda, paso a paso.** El diagrama sigue un nodo desde que entra a la frontera hasta que sale. ① Se pone la raíz en la frontera. ② Se saca un nodo según la estrategia (la caja ámbar: es lo único que cambia de un algoritmo a otro). ③ Se prueba si es la meta: si lo es, se reconstruye el camino siguiendo los padres. ④ Si no, se expande. ⑤ Cada hijo se compara con la tabla de alcanzados: si su estado es nuevo, o si llega más barato, entra a la frontera; si no, se descarta. La flecha de vuelta cierra el ciclo; la salida «sin solución» se toma cuando la frontera queda vacía.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html#03-diagrama-2))

¿Cuál nodo se saca en el paso 2? **Esa es la única diferencia entre las estrategias.** Si la frontera es una cola (el primero que entra es el primero que sale) se obtiene la búsqueda en anchura; si es una pila (el último que entra sale primero), la búsqueda en profundidad; si es una cola de prioridad ordenada por el costo g, la búsqueda de costo uniforme. Las tres estructuras de datos están en [Algoritmos y estructuras de datos](https://aaramirez.github.io/algoritmos/temario.html).

## Búsqueda en anchura y en profundidad, vistas como estrategias de un agente (los recorridos en sí están en Algoritmos y estructuras de datos)

Como recorridos de grafos, la anchura y la profundidad ya las conoces. Aquí importa otra cosa: qué tipo de ruta le dan al agente y a qué precio.

La **búsqueda en anchura** (*breadth-first search*, BFS) usa una frontera FIFO (*first in, first out*, el primero que entra es el primero que sale). Expande todos los nodos a una cuadra del depósito, después todos los de dos cuadras, y así por niveles. Por eso encuentra primero la solución con **menos pasos**, y una pequeña optimización es probar la meta cuando se genera un nodo, no cuando se saca: un nodo de la meta generado ya es la solución más corta en pasos. Es **completa** (*complete*): si hay solución y el factor de ramificación es finito, la encuentra.

Su problema es que «menos pasos» no es «menos costo». Del depósito a la entrega E, la anchura devuelve una ruta de 14 cuadras que cruza el centro y tarda 30 minutos. La mejor ruta tiene 18 cuadras y tarda 19. Para R-1, cuyo costo son los minutos, la anchura no es **óptima** (*cost-optimal*): solo lo es cuando todos los pasos cuestan lo mismo.

El otro problema es la memoria. Con factor de ramificación b y la solución a profundidad d, la anchura genera del orden de b^d nodos y los guarda todos, porque la frontera de un nivel es tan grande como el nivel entero. En la ciudad de 100 cruces eso no se nota (guarda 86 nodos para llegar a E), pero con b = 10 y d = 10 serían diez mil millones de nodos. En la búsqueda en anchura **la memoria se acaba antes que la paciencia**.

La **búsqueda en profundidad** (*depth-first search*, DFS) usa una frontera LIFO (*last in, first out*, una pila): expande siempre el nodo más profundo. En la ciudad, como los sucesores salen en el orden norte, este, sur, oeste, el robot se mete por la primera calle disponible y sigue sin mirar atrás hasta quedar sin salida; solo entonces retrocede a la última esquina con opciones. Encuentra una ruta rápido, pero no la mejor: del depósito a E devuelve una ruta de 50 cuadras y 83 minutos, que da vueltas por media ciudad.

La virtud de la profundidad es la memoria. En su versión en árbol (sin tabla de explorados) solo guarda el camino actual y los hermanos pendientes de cada nodo del camino: del orden de b·m nodos, donde m es la profundidad máxima del árbol. Es lineal, no exponencial. El precio: en un espacio infinito, o con ciclos sin control, puede bajar para siempre por una rama sin solución, así que no es completa. En la versión en grafo, con la tabla de explorados, es completa en espacios finitos como la ciudad, pero pierde la ventaja de memoria.

*Diagrama: **Anchura contra profundidad en la ciudad de R-1, del depósito a E.** Dos mapas lado a lado; cada cruce expandido lleva un círculo morado, más oscuro cuanto más tarde salió de la frontera. A la izquierda, la anchura: una mancha que crece en diagonales desde el depósito, 79 expansiones, y una ruta (azul) de 14 cuadras y 30 minutos que cruza el centro. A la derecha, la profundidad: un hilo que baja, sube y serpentea, 50 expansiones, y una ruta de 50 cuadras y 83 minutos. Arriba de cada mapa, la estructura de su frontera: una cola y una pila.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html#03-diagrama-3))

> **Laboratorio interactivo: El robot busca la ruta: anchura, profundidad o costo uniforme**
>
> Elige la estrategia y el destino y avanza paso a paso (o en automático). El mapa numera los cruces en el orden en que se expanden, marca la frontera con un anillo y, al final, dibuja la ruta encontrada. Toca una calle para cerrarla o abrirla y mira cómo cambia la búsqueda.
>

>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html#03-lab-1

## Costo uniforme: cuando los pasos no cuestan lo mismo

Si los pasos no cuestan lo mismo, la frontera tiene que ordenarse por lo que importa: el costo acumulado. La **búsqueda de costo uniforme** (*uniform-cost search*, UCS) saca siempre el nodo de menor g, el de camino más barato. Es el algoritmo de Dijkstra (1959) con una diferencia de uso: Dijkstra calcula las distancias a todos los nodos de un grafo explícito; la búsqueda de costo uniforme se detiene al llegar a la meta y genera los estados a medida que los necesita, así que sirve también para espacios enormes que nunca se escriben.

La búsqueda de costo uniforme se puede imaginar como una ola que se expande desde el inicio, no en anillos de igual número de pasos sino en **curvas de igual costo**: primero todo lo que se alcanza en 1 minuto, después en 2, y así. En la ciudad de R-1 esa ola corre rápido por las avenidas del borde (1 minuto por cuadra) y despacio por el centro (3 minutos). Del depósito a E encuentra la ruta de 19 minutos: baja por la columna 0 y vuelve por la fila 9, con 18 cuadras.

*Diagrama: **La ola de costo uniforme.** Cada cruce lleva su costo mínimo desde el depósito, en minutos, que es el orden en que la búsqueda de costo uniforme los saca de la frontera. Los números crecen de a 1 por las avenidas del borde y de a 3 por el centro: la ola llega a la esquina noreste, (9, 0), en 19 minutos, lo mismo que a E, que está mucho más cerca en cuadras. La ruta óptima a E (azul), de 19 minutos, sigue la ola por la columna 0 y la fila 9, aunque tenga cuatro cuadras más que la de la anchura.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html#03-diagrama-4))

Dos detalles hacen que la búsqueda de costo uniforme sea óptima. Primero, la prueba de meta se hace **al sacar** el nodo, no al generarlo: un camino a la meta recién generado puede no ser el más barato, porque quizá otro nodo de la frontera, todavía más barato, termina en un camino mejor. Segundo, si a un estado ya alcanzado se llega por un camino más barato, se reemplaza. Con esas dos reglas y costos positivos, el primer nodo meta que sale de la frontera tiene el menor costo posible.

El precio es que la búsqueda de costo uniforme explora en todas las direcciones por igual, también las que se alejan de la meta. Del depósito a C, la anchura expande 28 cruces y la de costo uniforme 52, casi el doble, porque explora hacia el sur y el este sin saber dónde está C. Su complejidad se escribe con C*, el costo de la solución óptima, y ε, el costo mínimo de un paso: del orden de b^(1 + ⌊C*/ε⌋) nodos en tiempo y en memoria. Cuando los costos son muy desparejos puede ser mucho peor que b^d. El capítulo 4 le agrega una pista sobre la dirección de la meta, y así nace A*.

### Práctica (en la terminal): Compara las estrategias en la ciudad de R-1

Vas a correr con el código de ejemplo todas las estrategias del capítulo sobre el mismo problema y a mirar la ruta que dibuja cada una. En la carpeta `iacl-ejemplo` (descárgala como en la práctica del capítulo 1), con el entorno activado:

```
# Windows
python -m busqueda --todos --hasta E
python -m busqueda --algoritmo anchura --hasta E
python -m busqueda --algoritmo costo_uniforme --hasta E

# macOS y Linux
python3 -m busqueda --todos --hasta E
python3 -m busqueda --algoritmo anchura --hasta E
python3 -m busqueda --algoritmo costo_uniforme --hasta E
```

1. En la tabla de `--todos`, ignora por ahora las tres últimas filas (voraz, A* e IDA*, del capítulo 4). Anota para cada estrategia el costo, los pasos, los nodos expandidos y la memoria.
2. Compara los dos dibujos: las calles de la ruta aparecen como `#`.
3. Repite con `--hasta C` y con `--hasta D`.

**Qué observar:** del depósito a E, la anchura y la profundización iterativa devuelven la ruta de menos cuadras (14) pero cuesta 30 minutos; la de costo uniforme y la bidireccional devuelven la de 19 minutos, con 18 cuadras; la profundidad devuelve una ruta absurda de 50 cuadras y 83 minutos. Mira la columna de memoria: la profundización iterativa guarda solo 18 nodos, pero expande 46.558, casi 600 veces más que la anchura (79). En los dibujos, la anchura cruza el centro en diagonal y la de costo uniforme rodea por las avenidas del borde. Con D, que está cerca y por avenidas baratas, anchura y costo uniforme expanden lo mismo (18) y solo cambia la ruta.

## Profundidad limitada y profundización iterativa

La profundidad gasta poca memoria pero puede perderse en una rama infinita; la anchura nunca se pierde pero gasta memoria exponencial. ¿Se puede tener lo mejor de las dos?

El primer paso es la **búsqueda en profundidad limitada** (*depth-limited search*): una búsqueda en profundidad que no expande nodos más allá de una profundidad ℓ. Así nunca baja para siempre. Pero hay que elegir ℓ: si es menor que la profundidad de la solución, no la encuentra; si es mucho mayor, encuentra soluciones largas. En la ciudad de 100 cruces se sabe que ninguna ruta sin ciclos necesita más de 99 cuadras, pero eso es una cota muy floja. En el mapa de R-1, el **diámetro** (*diameter*) es la mayor distancia en pasos entre dos cruces, y sería un límite mucho mejor si se conociera de antemano.

La **profundización iterativa** (*iterative deepening search*, IDS), propuesta por Richard Korf en 1985, evita elegir: prueba con límite 0, después 1, 2, 3..., hasta encontrar la meta. Cada iteración es una búsqueda en profundidad limitada que empieza de cero. Parece un desperdicio, porque los niveles de arriba se generan una y otra vez. Pero en un árbol que crece de forma exponencial casi todos los nodos están en el último nivel: con b = 10 y d = 5, la anchura genera 111.110 nodos y la profundización iterativa 123.450, apenas un 11 % más. A cambio, su memoria es lineal, del orden de b·d, como la de la profundidad, y encuentra la solución de menos pasos, como la anchura.

*Diagrama: **La profundización iterativa en un árbol de ejemplo.** Cuatro iteraciones en fila, con límites 0, 1, 2 y 3. En cada una, los nodos se numeran en el orden en que se expanden (en profundidad, de izquierda a derecha) y cada iteración vuelve a empezar desde la raíz. La meta (rosa) aparece en la última, antes de visitar el nodo blanco de la derecha. Abajo, la cuenta: los nodos del último nivel son la mayoría, así que repetir los niveles de arriba cuesta poco más que hacerlo una vez. Y la memoria de cada iteración es solo el camino actual y sus hermanos.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html#03-diagrama-5))

Esa cuenta supone un árbol que se ensancha mucho en cada nivel. En la ciudad de R-1 el espacio es un grafo con muchísimos ciclos y la búsqueda en árbol solo evita repetir cruces dentro del mismo camino, así que cada iteración vuelve a recorrer los miles de caminos distintos que llegan a los mismos cruces. Por eso, del depósito a E, la profundización iterativa expande 46.558 nodos contra 79 de la anchura, aunque guarde solo 18 en memoria. La lección es general: la profundización iterativa es la estrategia preferida cuando el espacio es enorme, la profundidad de la solución es desconocida y los estados casi no se repiten (el 15-*puzzle*, los juegos); en un grafo chico y con muchos caminos alternativos, una búsqueda en grafo con tabla de explorados es mucho mejor.

## Búsqueda bidireccional

Si la meta se conoce y las acciones se pueden deshacer, hay otra idea: buscar a la vez desde el inicio y desde la meta, y parar cuando las dos búsquedas se encuentren. Es la **búsqueda bidireccional** (*bidirectional search*), estudiada por Ira Pohl en 1971. La ventaja sale de la exponencial: dos búsquedas de profundidad d/2 generan del orden de 2·b^(d/2) nodos, muchísimo menos que b^d. Con b = 10 y d = 10, son 200.000 contra diez mil millones.

*Diagrama: **Dos olas que se encuentran.** A la izquierda, una sola búsqueda de costo uniforme desde el depósito: un círculo grande que tiene que llegar hasta E. A la derecha, la búsqueda bidireccional: un círculo desde el depósito y otro desde E, cada uno de la mitad del radio, que se tocan en el medio. El área de los dos círculos chicos es mucho menor que la del grande. Abajo, las cifras en la ciudad de R-1: 79 expansiones contra 65, con la misma ruta de 19 minutos.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html#03-diagrama-6))

Hay condiciones. Hace falta poder generar los **predecesores** de un estado, para buscar hacia atrás: en la ciudad es fácil, porque las calles son de doble sentido. Hace falta una meta explícita, no una condición («cualquier cruce con recarga» sirve si se buscan todos a la vez, «jaque mate» casi no). Y la condición de parada es más sutil de lo que parece: que las dos fronteras se toquen no garantiza que el primer encuentro sea el mejor camino. La versión con costos del código de ejemplo sigue avanzando hasta que el menor costo de una frontera más el menor de la otra ya no pueden mejorar el mejor encuentro conocido.

En la ciudad de R-1 la ganancia es modesta (de 79 a 65 expansiones hacia E) porque el mapa es chico y las olas chocan pronto con los bordes. En la variante ampliada de 40 × 40 cruces, la diferencia crece: 1.577 expansiones de costo uniforme contra 1.280 de la bidireccional. La ganancia de verdad aparece en espacios que se ramifican mucho, como los grafos de redes sociales o los acertijos.

## Completitud, optimalidad, tiempo y memoria: la tabla que las compara a todas

Para comparar estrategias se usan cuatro criterios:

- **Completitud** (*completeness*): ¿encuentra una solución siempre que exista (y avisa si no existe)?
- **Optimalidad en costo** (*cost optimality*): ¿encuentra la solución de menor costo?
- **Complejidad en tiempo** (*time complexity*): ¿cuántos nodos genera o expande?
- **Complejidad en espacio** (*space complexity*): ¿cuántos nodos guarda a la vez?

Las complejidades se expresan con b (factor de ramificación), d (profundidad de la solución más corta), m (profundidad máxima del árbol, que puede ser infinita), ℓ (límite de profundidad), C* (costo de la solución óptima) y ε (costo mínimo de una acción). La tabla sigue la de Russell y Norvig, para la versión en árbol de cada estrategia:

| Criterio | Anchura | Costo uniforme | Profundidad | Profundidad limitada | Profundización iterativa | Bidireccional |
|---|---|---|---|---|---|---|
| ¿Completa? | Sí¹ | Sí¹ ² | No | No | Sí¹ | Sí¹ ⁴ |
| ¿Óptima en costo? | Sí³ | Sí | No | No | Sí³ | Sí³ ⁴ |
| Tiempo | O(b^d) | O(b^(1+⌊C*/ε⌋)) | O(b^m) | O(b^ℓ) | O(b^d) | O(b^(d/2)) |
| Memoria | O(b^d) | O(b^(1+⌊C*/ε⌋)) | O(b·m) | O(b·ℓ) | O(b·d) | O(b^(d/2)) |

¹ Si b es finito y el espacio tiene una solución o es finito. ² Si todos los costos son al menos ε > 0. ³ Si todos los pasos cuestan lo mismo. ⁴ Si las dos direcciones usan anchura o costo uniforme.

Y la misma comparación, medida en la ciudad de R-1, del depósito a E, con los contadores del código de ejemplo:

| Estrategia | Costo (min) | Cuadras | Expandidos | Memoria (nodos) |
|---|---|---|---|---|
| Anchura | 30 | 14 | 79 | 86 |
| Profundidad (en grafo) | 83 | 50 | 50 | 95 |
| Costo uniforme | **19** | 18 | 79 | 89 |
| Profundización iterativa | 30 | 14 | 46.558 | **18** |
| Bidireccional | **19** | 18 | 65 | 83 |

> **Laboratorio interactivo: Contador de nodos y memoria: agranda el mapa**
>
> Mueve el tamaño de la ciudad (la variante ampliada del mapa canónico, de 10 × 10 a 60 × 60 cruces, sin calles cerradas) y compara cuántos nodos expande y cuánta memoria usa cada estrategia para ir del depósito a la entrega E. La profundización iterativa tiene un tope de expansiones: mira cuándo se pasa.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/03-busqueda-no-informada.html#03-lab-2

### Práctica (en la terminal): Agranda la ciudad y mide cómo crecen tiempo y memoria

Vas a usar la variante ampliada del mapa (`ciudad_ampliada` del código de ejemplo: la misma regla de costos en una cuadrícula de n × n, sin calles cerradas) para ver cómo crecen los contadores con el tamaño. En la carpeta `iacl-ejemplo`, con el entorno activado, guarda este programa como `crecer.py`:

```
"""Cómo crecen el trabajo y la memoria de cada estrategia al agrandar la ciudad (capítulo 03).

Uso (en la carpeta iacl-ejemplo): python crecer.py
"""
import time

from busqueda import ProblemaRuta, anchura, bidireccional, costo_uniforme, profundidad
from mundo.ciudad import ciudad_ampliada, preparar_terminal

preparar_terminal()
ESTRATEGIAS = {"anchura": anchura, "profundidad": profundidad,
               "costo uniforme": costo_uniforme, "bidireccional": bidireccional}
print(f"{'n':>3} {'estrategia':<15} {'costo':>6} {'expandidos':>11} {'memoria':>8} {'segundos':>9}")
for n in (10, 20, 40, 80):
    c = ciudad_ampliada(n)
    for nombre, buscar in ESTRATEGIAS.items():
        t = time.perf_counter()
        r = buscar(ProblemaRuta(c, c.deposito, c.punto("E")))
        print(f"{n:>3} {nombre:<15} {r.costo:>6g} {r.expandidos:>11} {r.memoria:>8} {time.perf_counter() - t:>9.3f}")
```

1. Córrelo con `python crecer.py` (en macOS y Linux, `python3 crecer.py`).
2. Cuando n se duplica, el número de cruces se multiplica por 4. Mira si los expandidos también.
3. Compara con la solución del código de ejemplo, que suma la profundización iterativa con un tope de 300.000 expansiones: `python -m cap03 --tamanos 10,20,40` (en macOS y Linux, `python3 -m cap03 --tamanos 10,20,40`).

**Qué observar:** en la variante ampliada, E queda siempre cerca de la esquina opuesta al depósito, así que la búsqueda recorre buena parte del mapa: la anchura y la de costo uniforme expanden cerca del 85 % y del 98 % de los cruces, y sus contadores se multiplican por 4 cada vez que n se duplica (con n = 40: 1.400 y 1.577). La bidireccional expande algo menos (1.280). La profundidad expande poco, pero su ruta es pésima: con n = 40 cuesta 529 minutos, contra 75 de la óptima. Aquí el espacio crece de forma polinómica (n² cruces) porque la búsqueda es en grafo; la exponencial del capítulo aparecería si se quitara la tabla de explorados, como hace la profundización iterativa. Los tiempos dependen de tu computadora.

> **Un caso real.** Los motores de rutas que usan los navegadores trabajan sobre grafos de calles con decenas de millones de nodos, construidos a partir de datos como los de OpenStreetMap. Una búsqueda de costo uniforme pura (el Dijkstra de los libros) tarda segundos en un grafo de un país, demasiado para responder a millones de consultas. Por eso combinan las ideas del capítulo: búsqueda **bidireccional** desde el origen y el destino, que reduce el área explorada, y preprocesamiento del grafo, que agrega atajos entre cruces importantes. Motores abiertos como OSRM, GraphHopper y Valhalla documentan públicamente estas técnicas, y el capítulo 4 agrega la pieza que falta: una heurística que oriente la búsqueda hacia la meta.

> **En la práctica.** **Elegir la estrategia de R-1.** Inés llevó a la reunión la tabla de la práctica. El jefe de operaciones se fijó primero en la ruta de la anchura: «14 cuadras suena mejor que 18». Inés le mostró que la de 14 tarda 30 minutos porque cruza el centro, y que la medida acordada en el capítulo 1 son los minutos. Descartaron la profundidad (83 minutos, «eso no es una ruta, es un paseo») y la profundización iterativa (ahorra memoria que al robot le sobra y repite miles de expansiones). Quedó la de costo uniforme, óptima en minutos. La objeción vino del equipo de sistemas: expande en todas las direcciones, también hacia donde no está la entrega, y con un mapa real de miles de cruces eso se nota. La solución, una pista sobre dónde queda la meta, es el tema del capítulo 4.

## La idea clave

Todas las búsquedas no informadas siguen el mismo bucle: sacar un nodo de la frontera, probar si es la meta y, si no, expandirlo. **La estrategia de búsqueda es solo el orden en que se saca algo de la frontera**: una cola da la anchura (menos pasos, memoria exponencial), una pila da la profundidad (memoria lineal, rutas malas), una cola de prioridad por costo da el costo uniforme (la ruta más barata). La profundización iterativa combina la memoria de la profundidad con la garantía de la anchura, a costa de repetir trabajo, y la bidireccional divide la profundidad en dos mitades. Elegir entre ellas es mirar la tabla de completitud, optimalidad, tiempo y memoria con los números de tu problema.

## Pruébate

### Pruébate

- **¿Qué diferencia hay entre un nodo y un estado?**
  Respuesta: El estado describe una situación del mundo (un cruce); el nodo es una entrada del árbol de búsqueda que guarda un estado más el camino que llevó a él: padre, acción y costo acumulado. El mismo estado puede aparecer en muchos nodos.
- **¿Qué estructura de datos usa la frontera en la anchura, en la profundidad y en el costo uniforme?**
  Respuesta: Una cola FIFO, una pila LIFO y una cola de prioridad ordenada por el costo acumulado g, respectivamente.
- **¿Por qué la anchura no encuentra la mejor ruta de R-1 del depósito a E?**
  Respuesta: Porque encuentra la ruta de menos cuadras, y en la ciudad las cuadras no cuestan lo mismo: la de 14 cuadras cruza el centro y tarda 30 minutos, mientras la mejor tiene 18 cuadras por el borde y tarda 19.
- **¿Por qué la búsqueda de costo uniforme prueba la meta al sacar el nodo de la frontera y no al generarlo?**
  Respuesta: Porque el primer camino a la meta que se genera puede no ser el más barato: otro nodo de la frontera, de menor costo, todavía podría llevar a la meta por menos. Al sacarlo, ya no queda en la frontera nada más barato.
- **Si la profundización iterativa repite los niveles de arriba en cada iteración, ¿por qué no es mucho más lenta que la anchura en un árbol?**
  Respuesta: Porque en un árbol que crece de forma exponencial casi todos los nodos están en el último nivel; con b = 10 y d = 5 repite solo un 11 % más de trabajo, y a cambio usa memoria lineal.
- **¿Qué necesita la búsqueda bidireccional que las otras no?**
  Respuesta: Una meta explícita y la posibilidad de generar los predecesores de un estado (acciones reversibles), para poder buscar hacia atrás desde la meta.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la búsqueda de costo uniforme con «prueba de meta temprana» y por qué deja de ser óptima?
   Pista: busca «uniform cost search early goal test optimality».
2. ¿Qué es la notación O grande y por qué O(b^d) y O(b^(d/2)) son tan distintas?
   Pista: busca «notación asintótica O grande crecimiento exponencial».
3. ¿Qué es la búsqueda de haz (*beam search*) y por qué la usan los modelos de lenguaje para generar texto?
   Pista: busca «beam search decoding».
4. ¿Qué propuso Edsger Dijkstra en su artículo de 1959 y qué otro problema resolvía en las mismas tres páginas?
   Pista: busca «A note on two problems in connexion with graphs 1959».
5. ¿Qué es la búsqueda bidireccional «front-to-front» y por qué es difícil hacerla eficiente con heurísticas?
   Pista: busca «bidirectional heuristic search meet in the middle MM algorithm».

## Para saber más

### Para saber más

- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) · el libro de Russell y Norvig; el capítulo 3 trata la búsqueda no informada y trae la tabla comparativa, en inglés
- [Introduction to the A* Algorithm](https://www.redblobgames.com/pathfinding/a-star/introduction.html) · la explicación visual de Amit Patel (Red Blob Games), que empieza por la anchura y el algoritmo de Dijkstra, en inglés
- [PathFinding.js](https://qiao.github.io/PathFinding.js/visual/) · demostración en el navegador para comparar anchura, Dijkstra y otras búsquedas en una cuadrícula, en inglés
- [aima-python: search](https://github.com/aimacode/aima-python) · el código del libro, con todas estas estrategias en Python, en inglés
