---
titulo: "Agentes, entornos y la formulación de problemas"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 02 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Agentes, entornos y la formulación de problemas

*Un robot que cruza una ciudad, un programa que juega ajedrez y un bot de póker son agentes, pero sus mundos no se parecen. Este capítulo da el vocabulario para describir un entorno, presenta cuatro arquitecturas de agente y enseña el paso que va antes de cualquier algoritmo: convertir una tarea en un problema con estados, acciones, meta y costo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html.

## Propiedades de un entorno: observable, determinista, episódico, estático, discreto, multiagente

En el capítulo 1, Inés Calderón y el jefe de operaciones de Reparto Ejemplo acordaron que R-1 debe elegir la acción que maximiza una medida de desempeño. Antes de escribir una línea de código, Inés necesita saber en qué clase de mundo va a actuar el robot, porque de eso depende qué tipo de programa sirve. No es lo mismo jugar al ajedrez, donde todo está a la vista y nada cambia mientras uno piensa, que manejar un taxi entre peatones que hacen lo que quieren.

> **Imagínalo así.** Piensa en la diferencia entre armar un rompecabezas sobre la mesa y cocinar para invitados. En el rompecabezas ves todas las piezas, cada movimiento hace exactamente lo que esperas y nadie te apura: puedes pensar media hora antes de poner una pieza. En la cocina no ves dentro del horno, el arroz a veces se pasa aunque sigas la receta, los invitados llegan cuando llegan y el agua sigue hirviendo mientras dudas. Las dos son tareas, pero la segunda exige otro tipo de cocinero.

Para describir un entorno con precisión, Russell y Norvig proponen un puñado de dimensiones, cada una con dos extremos. Se describe la **tarea**, no el agente: es el mundo el que es observable o no, determinista o no.

- **Totalmente observable** (*fully observable*) frente a **parcialmente observable** (*partially observable*). Si los sensores dan en cada momento todo lo que importa para decidir, el entorno es totalmente observable. En el ajedrez, el tablero completo está a la vista. En el póker, las cartas del rival no. Un R-1 real ve unas pocas cuadras con su cámara, no la ciudad entera.
- **Agente único** (*single-agent*) frente a **multiagente** (*multiagent*). ¿Hay otros agentes cuyas decisiones afectan el desempeño del nuestro? El ajedrez es multiagente y **competitivo**: lo que gana uno lo pierde el otro. Los vehículos que se ceden el paso en una esquina forman un entorno multiagente **cooperativo**, o parcialmente cooperativo. Un robot que arma un rompecabezas solo es agente único.
- **Determinista** (*deterministic*) frente a **no determinista** o **estocástico** (*nondeterministic*, *stochastic*). Si el estado siguiente queda fijado por el estado actual y la acción del agente, el entorno es determinista. Si la misma acción puede dar resultados distintos, no lo es; cuando además esos resultados tienen probabilidades conocidas, se dice estocástico. Mover un alfil es determinista; doblar en una esquina con lluvia, no del todo.
- **Episódico** (*episodic*) frente a **secuencial** (*sequential*). En un entorno episódico, la experiencia se divide en episodios independientes: un sistema que revisa piezas en una línea de producción decide sobre cada pieza sin que la decisión anterior importe. En uno secuencial, cada decisión afecta las siguientes: el primer giro de R-1 determina por qué calles podrá seguir.
- **Estático** (*static*) frente a **dinámico** (*dynamic*). Si el mundo no cambia mientras el agente piensa, es estático. Si sigue cambiando, es dinámico, y pensar demasiado ya es una forma de decidir (no hacer nada). Cuando el mundo no cambia pero el desempeño sí corre con el tiempo, como en el ajedrez con reloj, se lo llama **semidinámico** (*semidynamic*).
- **Discreto** (*discrete*) frente a **continuo** (*continuous*). Se aplica al estado, al tiempo, a las percepciones y a las acciones. El ajedrez tiene un número finito de posiciones y de jugadas; la posición y la velocidad de un taxi varían de forma continua.
- **Conocido** (*known*) frente a **desconocido** (*unknown*). Esta dimensión no habla del mundo sino de lo que sabe el agente sobre sus reglas. Si el agente conoce el resultado de cada acción (o sus probabilidades), el entorno es conocido. Un robot recién llegado a una ciudad sin mapa tiene que aprender qué pasa al doblar en cada esquina.

El caso más difícil combina todos los extremos complicados: parcialmente observable, multiagente, no determinista, secuencial, dinámico, continuo y desconocido. Es justamente el caso de manejar un taxi, y por eso los vehículos autónomos tardaron tanto en salir a la calle.

*Diagrama: **Cuatro entornos medidos con las mismas siete varas.** Cada fila es una propiedad y cada columna, una tarea: el ajedrez con reloj, el póker, un taxi autónomo y R-1 en su ciudad real. La celda dice de qué lado cae cada tarea; las celdas resaltadas son el lado difícil. La última columna, separada, es la versión simplificada de R-1 que usa la Parte 2 del curso: el mapa completo a la vista, calles que no cambian y movimientos que siempre salen como se planearon. Es una abstracción deliberada, que los capítulos 8, 11 y 13 irán deshaciendo.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html#02-diagrama-1))

Que la Parte 2 use un R-1 tan simplificado no es hacer trampa: es el punto de partida estándar de la IA clásica. Si el mapa es completo, las calles no cambian y el robot siempre llega adonde quiso ir, el problema de decidir se reduce a encontrar una secuencia de acciones antes de moverse. El capítulo 8 le quita al robot la vista completa (tendrá que deducir qué calles están cerradas), el 11 le agrega sensores que fallan y el 13 cierra calles a mitad del plan.

> **Laboratorio interactivo: Clasifica entornos y mira qué agente hace falta**
>
> Elige una tarea (ajedrez, taxi, póker, robot de reparto u otras) o arma la tuya moviendo cada propiedad. La lectura dice qué tan difícil es el entorno y qué tipo de agente necesitaría, con el capítulo del curso que lo trata.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html#02-lab-1

## Agentes reactivos, con modelo, basados en metas y basados en utilidad

El capítulo 1 definió la conducta de un agente como una **función del agente** (*agent function*): de cada secuencia de percepciones a una acción. La manera más ingenua de programarla es una tabla gigante con una fila por cada secuencia posible. No sirve: para un taxi con una cámara, la tabla tendría más filas que átomos tiene el universo. El trabajo de la IA es escribir **programas del agente** (*agent programs*) cortos que produzcan una buena conducta sin esa tabla. Russell y Norvig describen cuatro arquitecturas, de la más simple a la más general.

**Agente reactivo simple** (*simple reflex agent*). Mira solo la percepción actual y aplica **reglas condición-acción** (*condition-action rules*): «si la calle de enfrente está cerrada, dobla a la derecha». Es rápido y fácil de escribir, y funciona bien solo si la percepción actual alcanza para decidir, es decir, si el entorno es totalmente observable. Un R-1 reactivo puede quedarse dando vueltas para siempre alrededor de una manzana, porque no recuerda que ya pasó por ahí.

**Agente reactivo basado en modelo** (*model-based reflex agent*). Guarda un **estado interno** (*internal state*) que resume lo que no ve ahora: «la calle del oeste estaba cerrada hace dos cuadras». Para mantenerlo al día necesita un **modelo de transición** (*transition model*), cómo cambia el mundo con sus acciones, y un **modelo de sensores** (*sensor model*), cómo se refleja el mundo en lo que percibe. Sigue decidiendo con reglas, pero sobre su estado interno.

**Agente basado en metas** (*goal-based agent*). Además del modelo, tiene una **meta** (*goal*): una descripción de las situaciones deseables, como «estar en la entrega E». Ya no basta con reglas fijas: el agente tiene que preguntarse «si hago esto, ¿qué pasa?, ¿me acerca a la meta?». Encontrar la secuencia de acciones que lleva a la meta es **buscar** (capítulos 3 y 4) o **planificar** (capítulo 13). Es más lento que reaccionar, pero mucho más flexible: si cambia el destino, cambia la meta y el mismo programa sirve.

**Agente basado en utilidad** (*utility-based agent*). Las metas solo distinguen «llegué» de «no llegué». Una **función de utilidad** (*utility function*) da un número a cada estado o secuencia: llegar en 19 minutos es mejor que en 30, y sin pasar por el centro es mejor todavía. Es la versión interna de la medida de desempeño del capítulo 1. Cuando hay incertidumbre, el agente elige la acción de mayor **utilidad esperada** (*expected utility*), el tema del capítulo 12.

*Diagrama: **Cuatro arquitecturas de agente, de la más simple a la más general.** Cada columna muestra qué piezas tiene el programa del agente entre la percepción (arriba) y la acción (abajo). El reactivo simple solo tiene reglas condición-acción. El basado en modelo agrega un estado interno que actualiza con el modelo de transición y el de sensores. El basado en metas agrega la pregunta «¿qué pasa si hago esto?» y una meta. El basado en utilidad cambia la meta por una utilidad: «¿qué tan bueno sería?». Abajo, qué haría R-1 con cada una ante una calle cerrada.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html#02-diagrama-2))

Las cuatro arquitecturas pueden además **aprender** (*learning agents*): un elemento crítico compara lo que pasó con la medida de desempeño y un elemento de aprendizaje corrige las reglas, el modelo o la utilidad. Ese es el terreno de [Aprendizaje por refuerzo](https://aaramirez.github.io/aprendizaje-por-refuerzo/temario.html) y de [Aprendizaje automático](https://aaramirez.github.io/aprendizaje-estadistico/temario.html). R-1 no aprende: Inés le da el mapa, la meta y la utilidad, y el curso estudia qué puede hacer un agente con eso.

## Formular un problema: estado inicial, acciones, transiciones, prueba de meta y costo

Un agente basado en metas en un entorno observable, determinista, estático, discreto y conocido puede resolver su tarea en dos tiempos: primero piensa una secuencia de acciones que lo lleve a la meta y después la ejecuta sin mirar, porque nada lo va a sorprender. Esa manera de actuar se llama de **lazo abierto** (*open-loop*). Si el mundo puede sorprenderlo, conviene vigilar las percepciones mientras ejecuta, en **lazo cerrado** (*closed-loop*), y volver a pensar si algo sale distinto.

El primer tiempo, pensar, empieza por **formular el problema** (*problem formulation*): describir la tarea con cinco piezas que un algoritmo pueda manipular. Para R-1, que tiene que llevar un paquete del depósito a la entrega C:

1. **Los estados** (*states*) y el **estado inicial** (*initial state*). Un estado describe una situación del mundo con el detalle que importa. Aquí, un estado es el cruce donde está el robot: un par (x, y) con x e y entre 0 y 9. Hay 100 estados. El inicial es el depósito, (0, 0).
2. **Las acciones** (*actions*) disponibles en cada estado, ACCIONES(s). Desde un cruce, el robot puede ir al norte, al este, al sur o al oeste, siempre que la calle exista y no esté cerrada. Desde el depósito solo hay dos: este y sur.
3. **El modelo de transición** (*transition model*), RESULTADO(s, a): el estado al que lleva la acción a desde s. RESULTADO((0, 0), este) = (1, 0). Las acciones disponibles más el modelo de transición se resumen en la función **sucesores** (*successors*): de cada estado, la lista de pares acción y estado siguiente.
4. **La prueba de meta** (*goal test*). ¿Este estado es una meta? Aquí, ¿el cruce es (5, 4)? Puede haber varias metas («cualquier cruce con recarga») o una condición abstracta («jaque mate»).
5. **El costo de acción** (*action cost*), c(s, a, s′): cuánto cuesta cada paso, siempre positivo. Aquí, los minutos de la calle: 1, 2 o 3. El **costo de un camino** (*path cost*) es la suma de los costos de sus pasos.

Con esas piezas, una **solución** (*solution*) es una secuencia de acciones que lleva del estado inicial a uno que pasa la prueba de meta, y una **solución óptima** (*optimal solution*) es la de menor costo entre todas. Del depósito a C, la ruta óptima cuesta 15 minutos.

*Diagrama: **El problema de R-1, escrito con las cinco piezas.** A la izquierda, la esquina noroeste del mapa, con el depósito (la casita), la obra que corta tres calles, la entrega A y la entrega C. A la derecha, las cinco piezas con su valor para este problema: los estados (100 cruces), el estado inicial, las acciones, el modelo de transición con la función sucesores aplicada al depósito, la prueba de meta y el costo de cada calle. Abajo, la solución punteada del mapa (no la óptima) y su costo, sumado calle por calle: 18 minutos, contra 15 de la óptima. Las mismas cinco piezas son las que exige la clase `Problema` del código de ejemplo.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html#02-diagrama-3))

Los estados, las acciones y el modelo de transición definen juntos el **espacio de estados** (*state space*): un grafo dirigido cuyos nodos son los estados y cuyas aristas son las acciones. En la ciudad de R-1, ese grafo es literalmente el mapa, con 100 nodos y, como las calles son de doble sentido, dos aristas por cada calle abierta. Encontrar una ruta es encontrar un camino en ese grafo.

No siempre es así de literal. En el **8-*puzzle*** (rompecabezas deslizante de ocho fichas), ocho fichas numeradas y un hueco ocupan un tablero de 3 × 3, y la meta es ordenarlas deslizando fichas hacia el hueco. Un estado es una disposición del tablero; las acciones conviene describirlas como movimientos del hueco (arriba, abajo, izquierda, derecha), porque así son siempre cuatro como máximo; cada movimiento cuesta 1. Nadie dibuja ese grafo: se genera a medida que se necesita, a partir de la función sucesores.

En el código de ejemplo del curso, todo problema hereda de la clase `Problema` (en `busqueda/nucleo.py`) y define `es_meta(estado)`, `sucesores(estado)`, que devuelve tuplas (acción, estado siguiente, costo), y opcionalmente `h(estado)`, la heurística del capítulo 4. Los algoritmos de búsqueda no saben nada de calles ni de fichas: solo llaman a esos métodos. Esa separación entre la descripción del problema y el algoritmo que lo resuelve es la idea más importante del capítulo.

### Práctica (en la terminal): Pide los sucesores y cuenta el árbol de búsqueda

Vas a usar el código de ejemplo para ver la función sucesores en acción y medir la diferencia entre el espacio de estados de la ciudad (100 cruces) y el árbol de búsqueda que se genera desde el depósito. Si no lo bajaste en el capítulo 1, descárgalo como dice esa práctica. Entra a la carpeta `iacl-ejemplo` y activa el entorno.

```
# Windows (PowerShell)
cd $HOME\iacl-ejemplo
.venv\Scripts\Activate.ps1

# macOS y Linux
cd ~/iacl-ejemplo
source .venv/bin/activate
```

1. Guarda este programa como `arbol.py` en `iacl-ejemplo`:

```
"""Árbol de búsqueda contra espacio de estados en la ciudad de R-1 (capítulo 02).

Cuenta, para cada profundidad, cuántos nodos tiene el árbol de búsqueda (todas las secuencias de
acciones, aunque repitan cruces) y cuántos cruces distintos hay a esa distancia o menos.
Uso (en la carpeta iacl-ejemplo): python arbol.py
"""
from mundo.ciudad import Ciudad, preparar_terminal

preparar_terminal()
c = Ciudad.cargar()
print("Sucesores del depósito:", c.sucesores(c.deposito))
print("Sucesores de C:", c.sucesores(c.punto("C")))

nivel = {c.deposito: 1}          # cruce -> cuántos caminos de esta longitud terminan en él
vistos = {c.deposito}
total = 1
print(f"\n{'prof.':>5} {'nodos en ese nivel':>19} {'nodos acumulados':>17} {'cruces distintos':>17}")
print(f"{0:>5} {1:>19} {1:>17} {1:>17}")
for d in range(1, 21):
    siguiente = {}
    for cruce, n in nivel.items():
        for _, vecino, _ in c.sucesores(cruce):
            siguiente[vecino] = siguiente.get(vecino, 0) + n
    nivel = siguiente
    vistos |= set(nivel)
    en_nivel = sum(nivel.values())
    total += en_nivel
    print(f"{d:>5} {en_nivel:>19,} {total:>17,} {len(vistos):>17}".replace(",", "."))
```

2. Córrelo con `python arbol.py` (en macOS y Linux, `python3 arbol.py`).
3. La solución del código de ejemplo, `python -m cap02`, hace esta misma cuenta y además la de la práctica siguiente.

**Qué observar:** el depósito tiene solo dos sucesores, este y sur, cada uno con costo 1, y C tiene cuatro, todos de 3 minutos porque está en el centro. En la tabla, los cruces distintos crecen despacio y se detienen en 100 a la profundidad 18: el espacio de estados es chico. Los nodos del árbol, en cambio, se multiplican por entre 3 y 3,7 en cada nivel, porque el árbol cuenta cada manera distinta de llegar, incluidas las que van y vuelven por la misma calle: a la profundidad 18 ya son 1.735.657.234. Un algoritmo que no recuerde por dónde pasó trabaja sobre el árbol, no sobre el mapa. El capítulo 3 empieza justamente por ahí.

## El espacio de estados y su tamaño: del 8-*puzzle* al cubo de Rubik

El tamaño del espacio de estados dice mucho de qué algoritmos tienen alguna esperanza. Para contarlo hay que pensar en combinaciones. En el 8-*puzzle*, las nueve casillas (ocho fichas y el hueco) se pueden ordenar de 9! = 362.880 maneras, pero solo la mitad se puede alcanzar desde la meta deslizando fichas: el espacio tiene **181.440 estados**. Una computadora los recorre todos en menos de un segundo.

Un poco más grande, el 15-*puzzle* (4 × 4) tiene 16!/2, unos 1,05 × 10¹³ estados: diez billones. El 24-*puzzle* (5 × 5) tiene 25!/2, unos 7,8 × 10²⁴. El cubo de Rubik tiene exactamente 43.252.003.274.489.856.000 configuraciones alcanzables, unos 4,3 × 10¹⁹. Recorrerlas todas a mil millones por segundo llevaría más de mil años. Y los juegos de tablero son peores: Claude Shannon estimó en 1950 unas 10⁴³ posiciones de ajedrez, y el go en un tablero de 19 × 19 tiene unas 2,1 × 10¹⁷⁰ posiciones legales, según el cálculo exacto publicado en 2016.

*Diagrama: **Cuántos estados tiene cada problema, en escala logarítmica.** Cada barra es un problema y su largo es el número de dígitos de su cantidad de estados: la ciudad de R-1 (100 cruces, 3 dígitos), R-1 con seis entregas pendientes (6.400 estados), el 8-puzzle (181.440), el 15-puzzle, el cubo de Rubik, el ajedrez y el go. La línea punteada marca lo que una computadora puede recorrer entero en un día, a mil millones de estados por segundo: unos 10¹⁴. A la derecha de esa línea no alcanza con recorrer: hace falta buscar con inteligencia.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html#02-diagrama-4))

El tamaño crece rápido en cuanto el estado tiene que recordar más cosas. Si R-1 tiene que entregar los seis paquetes del día, ya no le basta saber en qué cruce está: también importa cuáles entregó. El estado pasa a ser (cruce, conjunto de entregas hechas), y como cada una de las seis entregas puede estar hecha o no, hay 100 × 2⁶ = 6.400 estados. Si además importa la batería en niveles de 0 a 100, se multiplica por 101. Cada variable que se agrega al estado multiplica el espacio.

Dos números conviene separar desde ahora. El **factor de ramificación** (*branching factor*), b, es cuántos sucesores tiene un estado: hasta 4 en la ciudad, entre 2 y 4 en el 8-*puzzle*, unos 35 en promedio en el ajedrez. La **profundidad** (*depth*), d, es cuántos pasos tiene la solución más corta. Un árbol de búsqueda con factor b tiene del orden de b^d nodos a la profundidad d, y esa exponencial, más que el tamaño del espacio, es la que manda en el capítulo 3.

> **Laboratorio interactivo: Explorador del espacio de estados de R-1**
>
> Toca un cruce del mapa para ponerlo como raíz y mueve la profundidad: el árbol de búsqueda crece nivel por nivel y el mapa marca los cruces que alcanza. Compara el número de nodos del árbol con el de cruces distintos, y activa «sin volver atrás» para ver cuánto se ahorra con solo no deshacer el último paso.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html#02-lab-2

### Práctica (en la terminal): Recorre los 181.440 estados del 8-puzzle

Vas a usar la función `profundidades()` del código de ejemplo, que recorre en anchura todo el espacio de estados del 8-*puzzle* desde la meta, y a contar cuántos estados hay a cada distancia. En la carpeta `iacl-ejemplo`, con el entorno activado:

```
# Windows
python -c "from busqueda.puzzle8 import profundidades; from collections import Counter; d = profundidades(); print(len(d), 'estados'); print(sorted(Counter(d.values()).items()))"

# macOS y Linux
python3 -c "from busqueda.puzzle8 import profundidades; from collections import Counter; d = profundidades(); print(len(d), 'estados'); print(sorted(Counter(d.values()).items()))"
```

1. Busca en la lista cuántos estados están a 20 movimientos o menos de la meta, y cuál es la distancia máxima.
2. Abre `busqueda/puzzle8.py` y mira cómo están escritas las cinco piezas del problema: el estado es una tupla de nueve números, `vecinos` da las acciones y sus resultados, y cada paso cuesta 1.

**Qué observar:** el recorrido termina en menos de un segundo con 181.440 estados, exactamente 9!/2. La distribución tiene forma de campana: la mayoría de los estados está a entre 18 y 26 movimientos de la meta (la cima está en 24, con 24.047 estados) y solo 2 están a la distancia máxima, 31. Con el 15-*puzzle* este mismo programa necesitaría guardar diez billones de estados en memoria: el mismo algoritmo que aquí es instantáneo allá es imposible.

## Abstraer: qué detalles del mundo se dejan fuera

La formulación de R-1 dice que un estado es «el cruce donde está el robot». Deja fuera muchísimo: el carril, la velocidad, el color de los semáforos, los baches, el viento, la carga de la batería, si el cliente está en casa. Ese acto de quitar detalles se llama **abstracción** (*abstraction*), y sin él no habría problema que resolver: un estado con todos los detalles del mundo real sería infinito.

> **Imagínalo así.** Un plano del metro es una abstracción excelente. No respeta las distancias reales, no muestra calles ni edificios, dibuja curvas como rectas. Y aun así, para decidir dónde combinar, es mucho mejor que una foto satelital, justamente porque deja fuera lo que no importa para esa decisión.

Una abstracción es **válida** (*valid*) si cada solución del problema abstracto se puede convertir en una solución del problema real. «Ir del cruce (0, 0) al (1, 0)» es una acción abstracta; la versión detallada incluye esperar el semáforo, cambiar de carril y esquivar un peatón, pero siempre existe alguna forma de hacerla. Si el mapa abstracto tuviera una calle que en realidad es de un solo sentido, la abstracción no sería válida: el robot planearía rutas imposibles. Y una abstracción es **útil** (*useful*) si ejecutar cada acción abstracta es más fácil que el problema original: cruzar una cuadra es un problema de control que el robot ya sabe resolver solo.

*Diagrama: **Tres niveles de abstracción para el mismo viaje.** Arriba, la ciudad como grafo: cruces y calles con su costo, el nivel en el que busca la Parte 2. En el medio, una sola cuadra con sus carriles, el semáforo y la vereda: el nivel del planificador de movimiento, que decide cómo cruzar. Abajo, las ruedas: velocidades y ángulos que cambian decenas de veces por segundo, el nivel del control. Cada nivel resuelve su problema y le da al de abajo una meta más chica. La columna de la derecha dice qué deja fuera cada nivel.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html#02-diagrama-5))

Elegir el nivel de abstracción es una decisión de diseño, no un detalle. Demasiado detalle hace el espacio enorme; demasiado poco hace que las soluciones no sirvan. Los robots reales trabajan con varios niveles a la vez: un planificador de rutas sobre el grafo de calles, un planificador de movimiento sobre un mapa local de unos metros y un controlador sobre los motores. Los dos niveles de abajo son el tema de [Robótica](https://aaramirez.github.io/robotica/temario.html).

## Descomponer problemas: submetas, grafos Y-O y cuándo conviene dividir

Algunas tareas se resuelven mejor partiéndolas. Si Inés le pide a R-1 «lleva el paquete a A y después vuelve al depósito», el problema se divide en dos **submetas** (*subgoals*): ir a A, y desde A volver. Cada una es una búsqueda de ruta más chica, y la solución completa es la concatenación de las dos. Dividir ayuda cuando las partes son **independientes**: resolver una no cambia la otra.

No siempre lo son. «Entrega A, B y C en cualquier orden» parece dividirse en tres rutas, pero el orden importa: la ruta a B depende de dónde quedó el robot después de A. Elegir el mejor orden de visita es el **problema del viajante** (*traveling salesman problem*, TSP), que es NP-difícil: no se conoce ningún algoritmo que lo resuelva en tiempo polinómico. Aquí descomponer sin cuidado da soluciones malas, y el capítulo 13 muestra cómo un planificador maneja metas que interactúan. Los problemas NP-difíciles se estudian en [Algoritmos y estructuras de datos](https://aaramirez.github.io/algoritmos/temario.html).

Para representar descomposiciones se usan **grafos Y-O** (*AND-OR graphs*). Un **nodo O** (*OR node*) es una elección: basta con resolver **uno** de sus hijos (ir por la avenida o por el centro). Un **nodo Y** (*AND node*) es una descomposición: hay que resolver **todos** sus hijos (llegar a A **y** volver). Una solución ya no es un camino sino un **subárbol solución** que, en cada nodo O, elige un hijo y, en cada nodo Y, incluye a todos.

Los grafos Y-O tienen otro uso muy práctico: los entornos no deterministas. Si R-1 no sabe si la obra ya liberó la calle (2, 1)–(3, 1), que en el mapa figura cerrada, su plan tiene que cubrir los dos casos. El robot elige una acción (nodo O) y el mundo «elige» el resultado (nodo Y: el plan debe funcionar para cada resultado posible). La solución es un **plan de contingencia** (*contingency plan*), con ramas del tipo «si la calle está abierta, pasa; si está cerrada, baja a la fila 3 y rodea la obra». Russell y Norvig llaman a este algoritmo búsqueda Y-O (*AND-OR search*); es la base de los planes condicionales del capítulo 13.

*Diagrama: **Un grafo Y-O para la tarea «entregar en A y volver».** El nodo raíz es un nodo Y (el arco lo marca): hay que resolver las dos submetas, ir a A y volver al depósito. Cada submeta es un nodo O con dos maneras de lograrla. Debajo de la opción «probar la calle de la obra», un nodo Y de otro tipo: el mundo no determinista. Si R-1 decide probar la calle de la obra, (2, 1)–(3, 1), el resultado puede ser «abierta» o «cerrada», y el plan necesita una respuesta para cada una. El subárbol resaltado es una solución: una elección en cada nodo O y todas las ramas en cada nodo Y.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/02-agentes-y-entornos.html#02-diagrama-6))

¿Cuándo conviene dividir? Cuando las submetas son casi independientes, cuando cada parte es mucho más chica que el todo (resolver dos problemas de profundidad d/2 cuesta del orden de 2·b^(d/2), muchísimo menos que b^d) y cuando hay una buena manera de unir las soluciones. La búsqueda bidireccional del capítulo 3 aprovecha exactamente esa cuenta: dos búsquedas de media profundidad en lugar de una completa.

> **Un caso real.** Los robots que mueven estantes en los grandes centros de distribución, como los que Amazon incorporó en 2012 al comprar la empresa Kiva Systems, trabajan con una abstracción parecida a la de R-1: el piso del almacén se divide en una cuadrícula de celdas marcadas con códigos en el suelo, y cada robot es un agente que va de celda en celda. El problema real es multiagente (cientos de robots que no deben chocar) y dinámico (llegan pedidos nuevos todo el tiempo), así que la formulación se complica: el estado incluye la posición de todos los robots y el tiempo, y se buscan rutas que no se crucen. Esa familia de problemas se conoce como búsqueda de caminos para varios agentes (*multi-agent path finding*, MAPF) y tiene su propia línea de investigación.

> **En la práctica.** **La ficha del problema.** Antes de programar nada, Inés escribió una ficha de una página para R-1, con las cinco piezas: estados (los 100 cruces), estado inicial (el depósito), acciones (las cuatro direcciones por calles abiertas), prueba de meta (el cruce de la entrega) y costo (los minutos de cada calle, que le pasó el equipo de operaciones a partir de los tiempos medidos). Al pie anotó lo que la ficha deja fuera a propósito: semáforos, tráfico variable, batería y calles que se cierran durante el día. El jefe de operaciones preguntó por qué no incluir todo desde el principio. La respuesta de Inés: «porque primero quiero un robot que encuentre una ruta; después le iremos devolviendo al mundo lo que le quitamos, de a una cosa por vez». El siguiente paso es elegir con qué estrategia buscar, el tema del capítulo 3.

## La idea clave

Un entorno se describe por siete propiedades (observable, multiagente, determinista, episódico, estático, discreto y conocido) y cada combinación pide otra arquitectura de agente: reactivo simple, con modelo, basado en metas o basado en utilidad. Cuando el entorno es observable, determinista, estático, discreto y conocido, un agente basado en metas puede resolver su tarea buscando una secuencia de acciones antes de moverse. Para eso, **antes de buscar una solución hay que formular bien el problema: estados, acciones, meta y costo**. Esa formulación define un espacio de estados cuyo tamaño crece de forma explosiva con cada variable que se agrega, y elegir qué dejar fuera (abstraer) o en qué partes dividirlo (descomponer) es tan importante como el algoritmo que se use después.

## Pruébate

### Pruébate

- **¿Por qué un R-1 real vive en un entorno parcialmente observable y el de la Parte 2 en uno totalmente observable?**
  Respuesta: El robot real solo ve unas pocas cuadras con sus cámaras y no sabe qué calles se cerraron más allá; el de la Parte 2 tiene el mapa completo y exacto, con todas las calles cerradas marcadas, y eso basta para decidir.
- **¿Qué tiene un agente basado en metas que no tiene un reactivo basado en modelo?**
  Respuesta: Una meta y la capacidad de preguntarse qué pasaría si hace cada acción: busca o planifica una secuencia que lleve a la meta, en lugar de aplicar reglas condición-acción fijas.
- **¿Cuáles son las cinco piezas de la formulación de un problema?**
  Respuesta: Los estados con su estado inicial, las acciones disponibles en cada estado, el modelo de transición (qué estado resulta de cada acción), la prueba de meta y el costo de cada acción.
- **Si R-1 tiene que hacer las seis entregas del día, ¿por qué el estado ya no puede ser solo el cruce?**
  Respuesta: Porque dos situaciones en el mismo cruce son distintas si en una ya entregó A y en la otra no: el estado tiene que recordar qué entregas faltan, y eso multiplica los estados por 2⁶ = 64, hasta 6.400.
- **¿Cuándo es válida una abstracción?**
  Respuesta: Cuando toda solución del problema abstracto se puede convertir en una solución del problema real; por ejemplo, cuando cada calle del mapa abstracto se puede recorrer de verdad.
- **En un grafo Y-O, ¿qué diferencia hay entre un nodo O y un nodo Y?**
  Respuesta: En un nodo O basta con resolver uno de los hijos (es una elección del agente); en un nodo Y hay que resolverlos todos (es una descomposición en submetas o los resultados posibles de una acción no determinista).

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Por qué solo la mitad de las permutaciones del 8-puzzle es alcanzable? ¿Qué es la paridad de una permutación?
   Pista: busca «paridad de permutaciones 15-puzzle Johnson Story 1879».
2. ¿Qué es el «número de Dios» del cubo de Rubik y cómo se demostró en 2010 que vale 20?
   Pista: busca «God's number is 20 cube20».
3. ¿Qué es un sistema de producción en la psicología cognitiva y qué relación tiene con las reglas condición-acción?
   Pista: busca «production system Newell Simon Human Problem Solving 1972».
4. ¿Cómo se estimó que el go tiene unas 2,1 × 10¹⁷⁰ posiciones legales?
   Pista: busca «number of legal Go positions Tromp Farnebäck».
5. ¿Qué es el problema del viajante y qué algoritmos exactos y aproximados se usan hoy para resolverlo?
   Pista: busca «Concorde TSP solver» y «heurística de Christofides».

## Para saber más

### Para saber más

- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) · el libro de Russell y Norvig; los capítulos 2 y 3 tratan estos temas, en inglés
- [aima-python](https://github.com/aimacode/aima-python) · el código oficial del libro en Python, con los agentes, los entornos y la formulación de problemas, en inglés
- [cube20.org](https://cube20.org/) · el sitio del cálculo que demostró que todo cubo de Rubik se resuelve en 20 movimientos o menos, en inglés
