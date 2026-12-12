---
titulo: "Búsqueda local y optimización"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 05 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Búsqueda local y optimización

*A veces el camino no importa: importa dónde se llega. Dónde poner los depósitos de Reparto Ejemplo, cómo acomodar ocho reinas sin que se ataquen. Este capítulo enseña a mejorar una solución de a poco, a escapar de los máximos locales que atrapan a quien solo sube, y a hacer evolucionar una población de soluciones, con el ascenso de colinas, el recocido simulado, el haz local y los algoritmos genéticos.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html.

## Problemas donde el camino no importa: las 8 reinas y la ubicación de depósitos

Hasta ahora, R-1 buscaba rutas: la respuesta era un camino, una secuencia de calles desde el depósito hasta una entrega. Pero no todos los problemas son así. Reparto Ejemplo piensa abrir dos depósitos nuevos en la ciudad, para que R-1 no tenga que salir siempre de la esquina noroeste. A la gerencia no le importa en qué orden Inés Calderón probó las ubicaciones: le importa dónde quedan. La respuesta es un **estado**, no un camino.

> **Imagínalo así.** Imagina que buscas el punto más alto de una sierra en medio de una niebla espesa. No tienes mapa y solo ves el suelo alrededor de tus pies. Lo razonable es dar un paso hacia donde el terreno sube y repetir. No te interesa recordar por dónde viniste: te interesa llegar arriba. El riesgo también es claro: puedes terminar en la cima de un cerrito, convencido de que estás en la montaña.

En estos problemas sirve la **búsqueda local** (*local search*): en lugar de construir un árbol de caminos, se mantiene un solo estado actual (o unos pocos) y se lo va cambiando por un **vecino** (*neighbor*), un estado que se obtiene con un cambio pequeño. Usa muy poca memoria, porque no guarda la frontera ni los explorados, y funciona en espacios enormes o infinitos donde una búsqueda sistemática ni siquiera podría empezar. A cambio, casi nunca garantiza encontrar la mejor respuesta.

El problema de juguete clásico es el de las **8 reinas** (*8-queens*): poner ocho reinas en un tablero de ajedrez sin que ninguna ataque a otra, ni en la misma fila, ni en la misma columna, ni en diagonal. Para la búsqueda local se usa una **formulación de estado completo** (*complete-state formulation*): cada estado ya tiene las ocho reinas, una por columna, aunque se ataquen. Hay $8^8 = 16.777.216$ estados, y solo 92 son soluciones. Un vecino se obtiene moviendo una reina dentro de su columna: cada estado tiene $8 \cdot 7 = 56$ vecinos. Para saber si un vecino es mejor hace falta una **función objetivo** (*objective function*): aquí, la cantidad $h$ de pares de reinas que se atacan, que hay que bajar hasta 0.

*Diagrama: **Un estado de las 8 reinas y sus 56 vecinos.** A la izquierda, un tablero con una reina por columna y $h = 13$ pares de reinas que se atacan. En cada casilla vacía, el valor de $h$ que tendría el tablero si la reina de esa columna se moviera ahí; los dos mejores vecinos (en verde) bajan a $h = 8$. A la derecha, el problema de los depósitos de R-1 con la misma forma: un estado son dos cruces de la ciudad, un vecino mueve un depósito a un cruce de al lado, y la función objetivo suma los minutos desde cada entrega hasta su depósito más cercano. En ámbar, el mejor par.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html#05-diagrama-1))

El problema de Inés tiene la misma forma. Un estado son dos cruces de la ciudad donde poner los depósitos. Un vecino mueve uno de los dos a un cruce contiguo por una calle abierta. Y la función objetivo suma, para cada una de las seis entregas, los minutos de ruta hasta el depósito más cercano, con los costos del mapa canónico. Con el depósito actual, en la esquina (0, 0), las seis entregas suman 85 minutos. Con 100 cruces hay 4.950 pares posibles: en este caso se pueden probar todos, y el mejor par, el cruce (5, 0) en la avenida norte junto con el (4, 9) en la avenida sur, suma **29 minutos**. Inés lo calculó así para tener contra qué comparar. Con tres depósitos, o con una ciudad de mil cruces, probarlo todo ya no sería posible.

Los problemas donde se busca el mejor estado según una función objetivo se llaman de **optimización** (*optimization*). Si la función mide algo malo, como los minutos o los ataques, se busca el mínimo; si mide algo bueno, el máximo. Es la misma idea con el signo cambiado, y por eso se habla de «ascenso de colinas» aunque se baje hacia el 0.

## El paisaje de estados: máximos locales, mesetas y crestas

Una imagen ayuda a entender todos los algoritmos del capítulo. Imagina los estados extendidos en el suelo, cada uno al lado de sus vecinos, y sobre cada estado, a una altura igual al valor de la función objetivo. Eso es el **paisaje del espacio de estados** (*state-space landscape*). Buscar es caminar por él buscando el punto más alto.

*Diagrama: **El paisaje del espacio de estados.** Un corte de una dimensión: la altura de la curva es el valor de la función objetivo de cada estado. El **máximo global** es el punto más alto de todos. Un **máximo local** es un pico más bajo, más alto que todos sus vecinos. Una **meseta** es un tramo plano: una meseta-escalón, de la que se puede seguir subiendo, y una meseta plana en lo alto de un máximo local. Una flecha marca dónde quedaría atrapado un escalador que solo sube si empieza en cada tramo.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html#05-diagrama-2))

Tres accidentes del terreno complican la búsqueda:

- Un **máximo local** (*local maximum*): un pico más bajo que el máximo global pero más alto que todos sus vecinos. Quien solo sube se queda ahí, porque todo paso lo baja.
- Una **meseta** (*plateau*): una zona plana, donde los vecinos valen lo mismo. Puede ser un máximo local plano o un **escalón** (*shoulder*) desde el que se puede seguir subiendo si se camina lo suficiente por lo plano.
- Una **cresta** (*ridge*): una secuencia de máximos locales muy juntos, en diagonal respecto de los movimientos posibles. Cada paso permitido baja, aunque la cresta en su conjunto sube.

En las 8 reinas, un máximo local es un tablero con, por ejemplo, $h = 1$ donde mover cualquier reina empeora las cosas. En los depósitos, es un par de cruces razonable, pero no el mejor, donde mover cualquiera de los dos depósitos a un cruce vecino aumenta los minutos.

> **Laboratorio interactivo: Paisaje 3D: suelta escaladores en distintos puntos y mira cuáles quedan atrapados en un máximo local**
>
> El paisaje tiene un pico global y varios picos más bajos. Pulsa «Soltar escaladores» y luego «Un paso» o «Subir hasta el final»: cada escalador va al vecino más alto y se detiene cuando ninguno lo mejora. Cambia la cantidad de escaladores y la «rugosidad» del terreno, y gira la vista. ¿Qué fracción llega al pico global? ¿Cuántos escaladores necesitas para que al menos uno lo logre casi siempre?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html#05-lab-1

## Ascenso de colinas y sus reinicios aleatorios

El algoritmo más simple es el **ascenso de colinas** (*hill climbing*): mirar todos los vecinos, moverse al mejor y repetir hasta que ningún vecino mejore. La versión que mira todos los vecinos y elige el mejor se llama de **máxima pendiente** (*steepest ascent*). Es la búsqueda codiciosa en su forma más pura: no recuerda nada, no mira más allá de un paso y no vuelve atrás.

```
función ascenso_de_colinas(problema):
    actual = estado inicial
    repetir:
        vecino = el mejor de los vecinos de actual
        si valor(vecino) no es mejor que valor(actual):
            devolver actual          # un máximo, quizá solo local
        actual = vecino
```

Es rapidísimo y se atasca casi siempre. En 1.000 tableros de 8 reinas elegidos al azar, el ascenso de colinas llega a una solución solo en el **13,7 %** de los casos, en unos 4 pasos. En el 86 % restante se atasca, en promedio a los 3 pasos, en un máximo local. Russell y Norvig, en el libro de referencia, dan cifras casi iguales. Que sea tan rápido es casi un defecto: sube derecho al primer cerro que encuentra.

Tiene varias variantes. El **ascenso estocástico** (*stochastic hill climbing*) elige al azar entre los vecinos que mejoran, con más probabilidad para los que más mejoran. El de **primera elección** (*first-choice hill climbing*) genera vecinos al azar y toma el primero que mejore, lo que conviene cuando cada estado tiene miles de vecinos. Y permitir **movimientos laterales** (*sideways moves*), pasos a un vecino igual de bueno, ayuda a cruzar mesetas: con hasta 100 pasos laterales seguidos, el ascenso en las 8 reinas resuelve el **95 %** de los tableros, aunque ahora tarda unos 19 pasos cuando acierta y unos 73 cuando falla.

La mejora más sencilla y más poderosa es otra: si se atasca, empezar de nuevo. El **ascenso de colinas con reinicios aleatorios** (*random-restart hill climbing*) repite el ascenso desde estados iniciales al azar hasta encontrar una solución. Si cada intento acierta con probabilidad $p$, hacen falta en promedio $1/p$ intentos. En las 8 reinas, con $p \approx 0{,}14$, son unos 7 intentos (6,1 reinicios en promedio en la práctica) y unos 22 pasos en total. El método es **completo con probabilidad 1**: con tiempo suficiente, algún reinicio cae en la cuesta del máximo global.

*Diagrama: **Ascenso de colinas con reinicios.** El flujo: generar un estado al azar; calcular el mejor vecino; si mejora, moverse a él y repetir; si no mejora, preguntar si el estado es una solución (en las 8 reinas, $h = 0$). Si lo es, terminar; si no, es un máximo local: anotarlo, contar un reinicio y volver a generar un estado al azar. A la derecha, las cifras de las 8 reinas: 14 % de éxito por intento, unos 7 intentos en promedio.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html#05-diagrama-3))

En los depósitos pasa lo mismo. Desde un par de cruces al azar, el ascenso a veces llega al óptimo de 29 minutos y a veces se queda en un par que suma 37 o 40, con un depósito en el borde oeste y otro lejos de casi todas las entregas, donde mover cualquiera un cruce empeora el total. Con unos pocos reinicios, el mejor resultado de todos llega al óptimo.

### Práctica (en la terminal): Ascenso de colinas y reinicios con las 8 reinas

Vas a correr el ascenso de colinas sobre 8 reinas desde muchos tableros al azar, con y sin movimientos laterales y con reinicios, con el módulo `local` del proyecto de ejemplo del curso. Si ya lo tienes del [capítulo 1](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html), entra a la carpeta `iacl-ejemplo` y activa su entorno virtual; si no, estos comandos lo descargan, lo descomprimen y crean el entorno (necesitas Python 3.11 o más nuevo; el proyecto solo usa la biblioteca estándar):

```
# Windows
cd $HOME
curl.exe -L -o iacl-ejemplo.zip https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip
Expand-Archive iacl-ejemplo.zip -DestinationPath .
cd iacl-ejemplo
python -m venv .venv
.venv\Scripts\activate

# macOS y Linux
cd ~
curl -L -o iacl-ejemplo.zip https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip
unzip iacl-ejemplo.zip
cd iacl-ejemplo
python3 -m venv .venv
source .venv/bin/activate
```

1. Corre la práctica del capítulo (tarda unos 10 segundos):

```
# Windows
python -m cap05

# macOS y Linux
python3 -m cap05
```

2. Mira la primera tabla: porcentaje de éxito y pasos promedio del ascenso de colinas en 1.000 tableros al azar, sin pasos laterales y con hasta 100, y la línea de los reinicios aleatorios.

**Qué observar:** el ascenso de colinas simple resuelve el 13,7 % de los tableros y se atasca en los demás en unos 3 pasos. Con movimientos laterales sube al 95 %, pero los fracasos ahora tardan unos 73 pasos en rendirse. Con reinicios resuelve siempre, con 6,1 reinicios en promedio. Las cifras son siempre las mismas porque el código usa semillas fijas.

## Recocido simulado: aceptar empeorar para escapar

El ascenso de colinas nunca da un paso hacia abajo, y por eso se atasca. Una caminata al azar, que elige cualquier vecino, nunca se atasca, pero tampoco llega a ninguna parte. El **recocido simulado** (*simulated annealing*) combina las dos: elige un vecino al azar; si es mejor, lo acepta siempre; si es peor, lo acepta solo con cierta probabilidad, que es alta al principio y baja con el tiempo.

> **Imagínalo así.** Los herreros y los fabricantes de vidrio conocen el **recocido** desde hace siglos: calientan el material y lo dejan enfriar despacio. A alta temperatura los átomos se mueven mucho y se reacomodan; al enfriarse lentamente, se van asentando en una estructura ordenada y de baja energía. Si se enfría de golpe, quedan trabados en un desorden, como un escalador atrapado en un cerrito.

La probabilidad de aceptar un empeoramiento es

$$
P(\text{aceptar}) = e^{-\Delta / T}
$$

donde $\Delta$ es cuánto empeora (por ejemplo, cuántos pares de reinas en ataque se agregan) y $T$ es la **temperatura** (*temperature*), un número que baja con el tiempo según un **programa de enfriamiento** (*cooling schedule*). Con $T = 2$, un paso que empeora en 1 se acepta el 61 % de las veces; con $T = 0{,}5$, el 14 %; con $T = 0{,}1$, casi nunca. Al principio, el recocido pasea por el paisaje y salta de una colina a otra; al final, se comporta como el ascenso de colinas.

*Diagrama: **Cuánto acepta empeorar el recocido.** Curvas de la probabilidad de aceptar un vecino peor, $e^{-\Delta/T}$, en función de la temperatura, para empeoramientos de 1, 2 y 4. A temperatura alta (a la derecha) casi todo se acepta; a temperatura baja (a la izquierda) casi nada. Abajo, la temperatura de un programa de enfriamiento geométrico, $T \leftarrow 0{,}995 \cdot T$, que empieza en 2 y tarda unos 1.500 pasos en bajar a 0,001.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html#05-diagrama-4))

La regla de aceptación viene del **algoritmo de Metropolis**, publicado en 1953 por Nicholas Metropolis y sus colegas para simular el comportamiento de los átomos de un material a cierta temperatura. Scott Kirkpatrick, Daniel Gelatt y Mario Vecchi, de IBM, la convirtieron en un método de optimización en un artículo de la revista *Science* de 1983, «Optimization by Simulated Annealing», donde la aplicaron a ubicar los componentes de un chip y al problema del viajante. Vlado Černý llegó a la misma idea por su cuenta y la publicó en 1985. Se demostró después que, si la temperatura baja lo bastante despacio, el recocido encuentra el óptimo global con probabilidad que tiende a 1; el problema es que «lo bastante despacio» puede ser muy lento.

La temperatura inicial y el ritmo de enfriamiento son las dos perillas que hay que ajustar. Si se empieza muy frío, el recocido es un ascenso de colinas al azar y se atasca. Si se enfría muy rápido, pasa lo mismo un poco después. Si se enfría muy lento, encuentra buenas soluciones pero tarda muchísimo. En 100 corridas sobre las 8 reinas, con temperatura inicial 2 y enfriamiento 0,995 (cada paso multiplica la temperatura por 0,995), el recocido resuelve el 86 %, en unos 770 pasos. Si se enfría más rápido, con 0,95, solo el 18 %, y con 0,9, el 5 %. Con 0,999 las resuelve todas, pero en unos 1.650 pasos.

> **Laboratorio interactivo: Recocido simulado con las 8 reinas: mueve la temperatura y el ritmo de enfriamiento**
>
> El tablero muestra el estado actual y la gráfica, el número de pares en ataque (y la temperatura) paso a paso. Pulsa «Correr» con los valores de partida. Después baja la temperatura inicial a 0,1 y corre varias veces: ¿cuántas terminan atascadas? Sube el enfriamiento a 0,999: ¿mejora el éxito? ¿cuánto más tarda? La lectura cuenta cuántos empeoramientos aceptó el recocido.
>
> Verde: reina sin conflictos. Rosa: atacada.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html#05-lab-2

## Búsqueda de haz local

Guardar un solo estado es arriesgado. La **búsqueda de haz local** (*local beam search*) guarda $k$ estados a la vez. En cada paso genera todos los vecinos de los $k$ estados, y si alguno es una solución, termina; si no, se queda con los $k$ mejores de toda esa lista y repite.

Parece lo mismo que correr $k$ ascensos de colinas en paralelo, pero no lo es. En $k$ ascensos independientes, cada uno sigue su camino sin enterarse de los demás. En el haz, los estados **comparten información**: si uno encuentra una zona muy buena, sus vecinos ocupan la mayoría de los $k$ lugares y los estados que estaban en zonas malas desaparecen. El esfuerzo se concentra donde está el progreso.

*Diagrama: **Haz local frente a k ascensos independientes.** Arriba, tres ascensos de colinas en paralelo, cada uno con su camino: dos quedan atascados en cerritos y uno llega arriba. Abajo, un haz de $k = 3$: en cada paso se juntan los vecinos de los tres estados y se quedan los tres mejores; en el segundo paso, los tres ya están en la ladera de la montaña grande, porque la zona buena desplazó a las malas. El riesgo, a la derecha: si todos los estados se juntan demasiado pronto en la misma colina, el haz pierde diversidad.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html#05-diagrama-5))

En las 8 reinas, un haz de $k = 4$ resuelve todos los tableros de prueba en unos 7 pasos cada uno; con $k = 10$, en menos de 5. Ese mismo rasgo de compartir es su debilidad: los $k$ estados pueden juntarse muy rápido en una sola región, y entonces el haz es un ascenso de colinas $k$ veces más caro. Para evitarlo existe la **búsqueda de haz estocástica** (*stochastic beam search*): en lugar de quedarse con los $k$ mejores, elige $k$ al azar, con probabilidad proporcional a qué tan buenos son. Algo de diversidad sobrevive. La idea de elegir con probabilidad según la calidad, y de combinar estados, lleva directo a la sección siguiente.

## Algoritmos genéticos: población, cruce y mutación

Un **algoritmo genético** (*genetic algorithm*, GA) es una búsqueda de haz estocástica en la que los estados nuevos no salen de modificar uno solo, sino de **combinar dos**. La inspiración es la evolución natural: una **población** (*population*) de individuos, donde los más aptos tienen más hijos, y los hijos mezclan rasgos de sus padres con algún cambio al azar. John Holland desarrolló la idea en la Universidad de Míchigan y la presentó en su libro *Adaptation in Natural and Artificial Systems* (1975).

Las piezas son cinco:

1. **Representación** (*encoding*): cada individuo es una cadena. En las 8 reinas, ocho cifras con la fila de cada reina, por ejemplo `24748552`. En los depósitos, la lista de cruces elegidos.
2. **Aptitud** (*fitness*): la función objetivo, de modo que más es mejor. En las 8 reinas, los pares de reinas que **no** se atacan: 28 es una solución.
3. **Selección** (*selection*): elegir a los padres con probabilidad proporcional a su aptitud.
4. **Cruce** (*crossover*): combinar dos padres. En el cruce de un punto se elige al azar un punto de corte, y el hijo toma el principio de un padre y el final del otro.
5. **Mutación** (*mutation*): con una probabilidad pequeña, cambiar una posición del hijo al azar, para que aparezcan rasgos que no estaban en ningún padre.

*Diagrama: **Una generación de un algoritmo genético en las 8 reinas.** De izquierda a derecha: una población de cuatro cadenas con su aptitud (pares que no se atacan); la selección, que elige padres con probabilidad proporcional a la aptitud (barras); el cruce de un punto, donde el hijo toma las primeras cifras de un padre y las últimas del otro (el corte, marcado con una línea); y la mutación, que cambia una cifra del hijo (en ámbar). El hijo, 32715124, tiene aptitud 22; la mutación de la séptima cifra lo sube a 24. Cada cifra es la fila de la reina de una columna, así que el hijo hereda las tres primeras columnas del tablero de un padre y las cinco últimas del otro.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html#05-diagrama-6))

El cruce tiene sentido cuando las partes de una buena solución sirven por separado. En las 8 reinas, las primeras tres columnas de un buen tablero son un bloque útil en sí mismo, y combinarlo con un buen final puede dar un tablero mejor que los dos padres. Si la representación mezcla partes que no tienen relación, el cruce es casi lo mismo que una mutación grande. Y no siempre gana: en las 8 reinas, un genético con 20 individuos y mutación 0,1 resuelve apenas uno de cada cuatro tableros en 1.000 generaciones, mucho peor que el haz o el recocido. Los genéticos brillan cuando el problema se descompone en bloques que se pueden heredar.

Para los depósitos, el cruce de Inés toma depósitos de los dos padres sin repetir, y la mutación mueve un depósito a un cruce cualquiera de la ciudad. Con 20 individuos, una tasa de mutación de 0,1 y 60 generaciones, el genético de la práctica termina en 29 o 30 minutos con cada una de las cinco semillas que prueba: en el óptimo o a un minuto de él. La tasa de mutación es la perilla clave. Sin mutación, en pocas generaciones casi todos los individuos son iguales y la población se estanca lejos del óptimo. Con una mutación muy alta, el mejor par encontrado es bueno, pero por otra razón: cada hijo se parece tan poco a sus padres que el algoritmo se volvió una búsqueda al azar que guarda el mejor, y el promedio de la población no mejora. Con 4.950 pares posibles, probar al azar alcanza; con millones, no.

> **Laboratorio interactivo: Algoritmo genético que ubica los depósitos del robot: cambia la tasa de mutación y mira evolucionar la población**
>
> Cada punto del mapa es un depósito de algún individuo de la población; el mejor par está resaltado, con líneas hacia las entregas que atiende. La gráfica muestra, generación a generación, los minutos del mejor individuo y el promedio de la población, frente al óptimo de 29. Pulsa «Evolucionar» con mutación 0,1; después prueba 0 y 0,9. Cambia a tres depósitos: ¿llega al óptimo de 21?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html#05-lab-3

### Práctica (en la terminal): Recocido, haz y depósitos: las otras tablas de la práctica

Con el proyecto `iacl-ejemplo` de la práctica anterior, vas a mirar las otras tablas de la misma salida: el recocido simulado con varias temperaturas y ritmos de enfriamiento, el haz local con distintos $k$ y los depósitos de R-1 comparados con el óptimo exacto. Después vas a probar combinaciones propias de temperatura y enfriamiento.

```
# Windows
python -m cap05 --temperatura 3 --enfriamiento 0.99
python -m cap05 --temperatura 2 --enfriamiento 0.999

# macOS y Linux
python3 -m cap05 --temperatura 3 --enfriamiento 0.99
python3 -m cap05 --temperatura 2 --enfriamiento 0.999
```

**Qué observar:** con temperatura 2, enfriar con 0,995 resuelve el 86 % de las corridas, con 0,95 el 18 % y con 0,999 todas, a cambio de más del doble de pasos. Con 3 y 0,99, alrededor del 63 %. En los depósitos, el programa calcula primero el óptimo probando las 4.950 parejas (29 minutos, con depósitos en (5, 0) y (4, 9)); el genético termina en 29 o 30 y un solo ascenso de colinas en 29, 37 o 40, según la semilla. Mira también el haz: con $k = 1$ se parece a un ascenso de colinas; con $k = 4$ ya resuelve todas las corridas.

## Metaheurísticas en la industria, en una línea (están en Investigación de operaciones)

Los algoritmos de este capítulo son las primeras **metaheurísticas** (*metaheuristics*): estrategias generales para guiar una búsqueda local en cualquier problema de optimización. La industria usa también la **búsqueda tabú** (*tabu search*), de Fred Glover (1986), que prohíbe volver a estados recientes; la **optimización por colonias de hormigas** (*ant colony optimization*), de Marco Dorigo (1992); y la búsqueda local guiada. Bibliotecas como Google OR-Tools las traen listas para ruteo de vehículos, y es probable que la empresa de reparto de tu barrio arme sus rutas con alguna. Cómo se combinan con la programación lineal y entera, y cómo se eligen en la práctica, se estudia en [Investigación de operaciones](https://aaramirez.github.io/investigacion-de-operaciones/temario.html).

La búsqueda local también vive dentro de otros algoritmos. El aprendizaje de las redes neuronales es, en el fondo, un descenso por la pendiente de una función de error en un paisaje de millones de dimensiones, con sus propios mínimos locales y mesetas; eso se cuenta en [Aprendizaje profundo](https://aaramirez.github.io/aprendizaje-profundo/temario.html). Y el algoritmo de mínimos conflictos del [capítulo 7](https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html) es un ascenso de colinas para problemas de restricciones.

> **Un caso real.** En 2006, la NASA lanzó la misión Space Technology 5, tres microsatélites para estudiar la magnetosfera de la Tierra. Cada uno llevaba una antena de comunicaciones con una forma retorcida que ningún ingeniero habría dibujado: la diseñó un algoritmo genético. Un equipo del centro de investigación Ames de la NASA, con Gregory Hornby y Jason Lohn entre sus autores, codificó cada antena como un pequeño programa de construcción, con instrucciones del tipo «avanzar» y «girar», evaluó la aptitud de cada diseño con un simulador electromagnético y dejó evolucionar la población entre millones de diseños posibles. La antena cumplió los requisitos de la misión y fue uno de los primeros diseños hechos por evolución artificial que llegaron al espacio. Lo que hizo falta no fue saber de antenas, sino una buena representación y una función de aptitud bien escrita.

> **En la práctica.** **Los dos depósitos.** Inés presentó a la gerencia tres cifras: 85 minutos con el depósito actual, 29 con el mejor par de depósitos y 21 con tres. El mapa del mejor par mostraba una ubicación en la avenida norte y otra en la avenida sur, lejos del centro caro. Alguien preguntó por qué no usar siempre la fuerza bruta. «Con dos depósitos y cien cruces son cinco mil combinaciones», explicó Inés. «Con cinco depósitos en la ciudad ampliada que quieren para el año que viene, son más de lo que se puede probar en un año. Para eso uso el recocido y el genético, y la fuerza bruta solo para comprobar que funcionan donde todavía se puede».

## La idea clave

En la búsqueda local importa el estado final, no el camino: se mantiene uno o unos pocos estados y se los mejora con cambios pequeños, usando muy poca memoria. El ascenso de colinas sube al mejor vecino hasta que ninguno mejora, y por eso queda atrapado en máximos locales, mesetas y crestas: en las 8 reinas resuelve solo el 14 % de los tableros. Los reinicios aleatorios, los pasos laterales y el recocido simulado, que acepta empeorar con probabilidad $e^{-\Delta/T}$ mientras la temperatura baja, son formas de escapar. El haz local comparte información entre $k$ estados y los algoritmos genéticos combinan soluciones con cruce y mutación. Mejorar de a poco funciona, siempre que haya una forma de escapar de los máximos locales.

## Pruébate

### Pruébate

- **¿Qué es una formulación de estado completo y por qué la usa la búsqueda local en las 8 reinas?**
  Respuesta: Una formulación donde cada estado ya es una configuración entera (las ocho reinas puestas, una por columna), aunque viole las reglas. Así la búsqueda puede ir mejorando un estado completo con cambios pequeños, en lugar de construirlo pieza por pieza.
- **¿Por qué el ascenso de colinas se atasca en un máximo local?**
  Respuesta: Porque solo se mueve a un vecino mejor. En un máximo local todos los vecinos son peores, así que se detiene aunque haya estados mucho mejores más lejos.
- **Si cada intento de ascenso de colinas acierta con probabilidad 0,25, ¿cuántos intentos hacen falta en promedio con reinicios aleatorios?**
  Respuesta: 1/0,25 = 4 intentos.
- **En el recocido simulado, con T = 1, ¿con qué probabilidad se acepta un vecino que empeora en 2?**
  Respuesta: e^(−2/1) = e^(−2) ≈ 0,135, es decir, un 13,5 % de las veces.
- **¿En qué se diferencia la búsqueda de haz local de correr k ascensos de colinas en paralelo?**
  Respuesta: En el haz se juntan los vecinos de los k estados y se quedan los k mejores de todos: los estados comparten información y el esfuerzo se concentra en las zonas buenas. Los k ascensos independientes no se enteran unos de otros.
- **¿Qué pasa en un algoritmo genético si la tasa de mutación es 0?**
  Respuesta: La población solo puede recombinar lo que ya tiene: pierde diversidad y se estanca, porque ningún rasgo nuevo aparece.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el problema del viajante (TSP) y qué es el movimiento 2-opt que usan casi todas las búsquedas locales para él?
   Pista: busca «2-opt traveling salesman local search».
2. ¿Qué es el templado paralelo (*parallel tempering*) y en qué se diferencia del recocido simulado?
   Pista: busca «parallel tempering replica exchange».
3. ¿Qué es el teorema de *No Free Lunch* para la optimización y qué dice sobre la «mejor» metaheurística?
   Pista: busca «no free lunch theorem optimization Wolpert Macready».
4. ¿Qué son las estrategias evolutivas, como CMA-ES, y en qué se diferencian de los algoritmos genéticos de Holland?
   Pista: busca «CMA-ES evolution strategy».
5. ¿Qué es el recocido cuántico (*quantum annealing*) y qué problemas intentan resolver con él las computadoras de D-Wave?
   Pista: busca «quantum annealing D-Wave optimization».

## Para saber más

### Para saber más

- [Optimization by Simulated Annealing](https://www2.stat.duke.edu/~scs/Courses/Stat376/Papers/TemperAnneal/KirkpatrickAnnealScience1983.pdf) · el artículo de Kirkpatrick, Gelatt y Vecchi en Science (1983), en PDF y en inglés
- [Automated Antenna Design with Evolutionary Algorithms](https://ntrs.nasa.gov/citations/20060024675) · el informe de la NASA sobre la antena evolucionada de Space Technology 5, en inglés
- [Routing Options](https://developers.google.com/optimization/routing/routing_options) · las metaheurísticas de búsqueda local de Google OR-Tools para ruteo de vehículos, en inglés
- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) · el libro de referencia de Russell y Norvig, con el capítulo de búsqueda local y código, en inglés
