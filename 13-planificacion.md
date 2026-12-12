---
titulo: "Planificación automática"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 13 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Planificación automática

*Seis paquetes, una batería que dura 50 minutos, capacidad para tres y un punto de recarga en la otra punta de la ciudad. Encontrar una ruta ya no alcanza: R-1 necesita un plan, una secuencia de acciones que deje todo entregado. Este capítulo describe las acciones por sus precondiciones y efectos, deja que un planificador genérico arme el día y le enseña al robot a replanificar cuando una calle se cierra.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html.

## Qué es planificar: de la búsqueda de rutas a la secuencia de acciones

Hasta ahora, R-1 resolvió problemas de una sola pieza: ir de un cruce a otro (capítulos 3 y 4), elegir una ruta con riesgo de lluvia (capítulo 12). El lunes, Inés Calderón le dio el encargo completo. En el depósito hay seis paquetes, uno para cada punto de entrega, de A a F. R-1 puede llevar como mucho tres a la vez. Su batería dura 50 minutos de marcha y solo se recarga en la estación del borde este, la R del mapa, en 10 minutos. Al final del día tiene que volver al depósito. ¿Qué hace, y en qué orden?

La pregunta parece de rutas, pero no lo es. El estado ya no es solo el cruce donde está R-1: es también qué paquetes lleva, cuáles entregó, cuáles siguen en el depósito y cuánta batería le queda. Y las acciones ya no son solo «ir al norte»: son cargar, entregar, recargar e ir. **Planificar** (*planning*) es encontrar una secuencia de acciones que lleve de un estado inicial a uno que cumpla una meta, cuando el estado tiene muchas partes y cada acción cambia solo algunas.

> **Imagínalo así.** Piensa en la lista de pendientes de un sábado: pasar por el banco antes de que cierre, comprar el regalo, ir a la fiesta con el regalo y volver con el auto antes de las ocho porque lo necesita tu hermana. Cada tarea exige que algo ya sea cierto (tener el dinero, tener el regalo) y deja otras cosas ciertas o falsas (ya no tienes el regalo, el auto está en la fiesta). Ordenar el día es encadenar tareas para que cada una encuentre lo que necesita. Eso es planificar.

En principio, es otra búsqueda en un espacio de estados, como las de la parte 2. La diferencia es el tamaño y la forma de describirlo. El día de R-1 tiene 8 lugares (el depósito, las seis entregas y la recarga), 11 niveles de batería y, para cada paquete, tres situaciones (en el depósito, en el robot, entregado): unos 64.000 estados, con solo seis paquetes. Con veinte paquetes serían miles de millones. Nadie escribe a mano la función de sucesores de ese espacio. La idea central de la planificación automática es otra: describir **cada acción por separado**, con lo que necesita y lo que cambia, y dejar que un programa genérico, el **planificador** (*planner*), arme el espacio y lo recorra. El mismo planificador sirve para el día de R-1, para apilar bloques o para mover contenedores en un puerto: solo cambia la descripción.

## STRIPS y PDDL: precondiciones, efectos y metas

Entre 1966 y 1972, en el Stanford Research Institute, un robot llamado Shakey se movía entre habitaciones empujando cajas. Fue el primer robot que razonaba sobre sus propias acciones, y para planificarlas Richard Fikes y Nils Nilsson publicaron en 1971 un lenguaje y un planificador que llamaron **STRIPS** (*Stanford Research Institute Problem Solver*). Su manera de describir acciones sigue siendo, medio siglo después, la base de la planificación clásica.

En STRIPS, un **estado** es un conjunto de hechos verdaderos, escritos como átomos de lógica (capítulo 8): `En(Deposito)`, `EnRobot(PA)`, `Bateria(7)`. Todo lo que no está en el conjunto es falso: es la **suposición del mundo cerrado** (*closed-world assumption*). Cada **acción** tiene tres listas:

- **Precondiciones** (*preconditions*): los hechos que deben ser verdaderos para poder ejecutarla.
- **Lista de agregar** (*add list*): los hechos que pasan a ser verdaderos.
- **Lista de borrar** (*delete list*): los hechos que dejan de serlo.

Una acción se puede aplicar en el estado $s$ si sus precondiciones están en $s$, y el estado que resulta es

$$
s' = (s - \text{borrar}) \cup \text{agregar}
$$

Lo que no aparece en las listas no cambia. Esa regla simple resuelve el **problema del marco** del capítulo 9, el de tener que decir explícitamente todo lo que una acción **no** cambia: en STRIPS, por omisión, todo sigue igual.

*Diagrama: **Anatomía de una acción STRIPS.** En el centro, la acción `Entregar(PC)` de R-1 con sus tres listas: precondiciones (R-1 está en C, lleva el paquete PC y su contador de carga vale 3), agregar (PC entregado, carga 2) y borrar (ya no lleva PC, la carga ya no es 3). A la izquierda, el estado antes, como un conjunto de hechos: las precondiciones aparecen marcadas y se cumplen todas. A la derecha, el estado después: se tachan los hechos borrados, se agregan los nuevos y el resto, como la batería o el lugar, se copia igual.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html#13-diagrama-1))

Las acciones se escriben como **esquemas** (*action schemas*) con variables, y el planificador las **aterriza** (*grounding*): genera una acción concreta por cada combinación de objetos. El proyecto del curso usa un **PDDL simplificado**, con la misma idea y menos paréntesis. Así se ve el esquema de entregar en el día corto del primer laboratorio, donde R-1 lleva cada paquete en un hueco `?h`:

```
ACCION Entregar(?p:paquete, ?h:hueco, ?x:lugar)
  PRE    En(?x), Destino(?p,?x), Lleva(?p,?h)
  EFECTO Entregado(?p), Libre(?h), -Lleva(?p,?h)
```

El signo menos marca lo que se borra. La meta también es un conjunto de hechos: `Entregado(PA), …, Entregado(PF), En(Deposito)`. Un estado cumple la meta si contiene todos esos hechos, aunque tenga otros.

**PDDL** (*Planning Domain Definition Language*, lenguaje de definición de dominios de planificación) es el estándar real. Lo propuso en 1998 un comité encabezado por Drew McDermott para la primera **Competencia Internacional de Planificación** (*International Planning Competition*, IPC), que desde entonces se repite cada pocos años y que obligó a todos los planificadores a leer el mismo idioma. PDDL separa el **dominio**, con los tipos, los predicados y los esquemas de acción, del **problema**, con los objetos, el estado inicial y la meta. Así, un mismo dominio de logística sirve para mil problemas distintos.

> **Laboratorio interactivo: Planifica el día del robot en PDDL simplificado**
>
> Elige el día corto de R-1 o el mundo de bloques, cambia lo que quieras en el texto y pulsa «Planificar». El laboratorio lee el dominio, aterriza las acciones, busca con A* y muestra el plan y cuántos nodos expandió. Prueba a quitar una precondición o a cambiar la capacidad del robot y mira qué plan absurdo, o qué falta de plan, aparece.
>
> Prueba: en el día corto, borra `En(?x),` de las precondiciones de Entregar; agrega `H3` a los huecos; o quita `Tramo(C,Recarga), Tramo(Recarga,C),` del inicio.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html#13-lab-1

Lo que el laboratorio deja ver es la gran ventaja de describir acciones en lugar de programar la búsqueda: si borras la precondición `En(?x)` de entregar, el planificador encuentra planes en que R-1 entrega paquetes sin moverse del depósito, porque nada se lo impide. El planificador no sabe nada de robots: hace exactamente lo que la descripción permite. Escribir bien el dominio es la mitad del trabajo, igual que formular bien el problema en el capítulo 2.

## Planificar hacia adelante y hacia atrás, con heurísticas independientes del dominio

Con un dominio en STRIPS hay dos maneras naturales de buscar un plan.

La **planificación hacia adelante** (*forward planning*, o **progresión**) parte del estado inicial, prueba cada acción aplicable, calcula el estado que resulta y sigue hasta encontrar uno que cumpla la meta. Es la búsqueda de siempre, con anchura o A*, en el espacio de estados. Su problema es el **factor de ramificación**: en un estado cualquiera del día de R-1 hay muchas acciones aplicables, y la mayoría no acerca a la meta.

La **planificación hacia atrás** (*backward planning*, o **regresión**) parte de la meta y pregunta qué acción podría haberla dejado cumplida. Una acción es **relevante** para la meta $g$ si agrega algún hecho de $g$ y no borra ninguno. Entonces la meta anterior, la que tendría que ser cierta antes de ejecutarla, es

$$
\text{regresión}(g, a) = (g - \text{agregar}(a)) \cup \text{pre}(a)
$$

y se sigue hasta llegar a una meta que ya sea cierta en el estado inicial. Hacia atrás solo se consideran acciones que sirven para algo, pero cada nodo ya no es un estado completo sino un conjunto de condiciones, y muchos de esos conjuntos son imposibles: la regresión puede pedir que A esté sobre B y B sobre A a la vez, y sin conocimiento del dominio no se da cuenta.

*Diagrama: **Hacia adelante y hacia atrás en el mundo de bloques.** El problema es la anomalía de Sussman: C está sobre A y la meta es A sobre B y B sobre C. A la izquierda, la progresión: desde el estado inicial salen las acciones aplicables (bajar C a la mesa, poner B sobre C, poner C sobre B) y cada nodo es una configuración completa de bloques; el camino resaltado llega a la meta en tres acciones. A la derecha, la regresión: desde la meta salen las acciones que la logran y cada nodo es un conjunto de condiciones; algunas ramas piden cosas imposibles, como A sobre B y B sobre A. Abajo, los contadores del proyecto: hacia adelante con anchura, 10 nodos expandidos; hacia atrás, 16, de los cuales 12 son metas imposibles.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html#13-diagrama-2))

Para probarlas, el capítulo usa el mundo de bloques, el banco de pruebas más famoso del área, y su problema más famoso: la **anomalía de Sussman** (*Sussman anomaly*), que Gerald Sussman describió en 1973. C está sobre A, B está en la mesa, y la meta es A sobre B y B sobre C. Si intentas lograr las metas de a una, cualquiera que logres primero estorba a la otra: para poner A sobre B hay que bajar C, pero si después pones B sobre C tienes que desarmar lo hecho. El plan correcto intercala las dos: bajar C a la mesa, poner B sobre C y poner A sobre B.

> **Laboratorio interactivo: Mundo de bloques: hacia adelante contra hacia atrás, nodo por nodo**
>
> Pulsa «Paso» para expandir un nodo en cada búsqueda. A la izquierda, la progresión dibuja cada estado como pilas de bloques; a la derecha, la regresión muestra cada meta como su lista de condiciones, con las imposibles marcadas. Compara los contadores de nodos expandidos y generados y mira en qué momento cada una encuentra el plan.
>
> Inicio: C sobre A, A y B en la mesa. Meta: A sobre B y B sobre C. Las dos búsquedas son en anchura y prueban la meta al generar cada nodo, como el proyecto.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html#13-lab-2

La planificación moderna resolvió el problema del factor de ramificación con **heurísticas independientes del dominio** (*domain-independent heuristics*): estimaciones del costo hasta la meta que se calculan automáticamente a partir de la descripción STRIPS, sin que nadie las invente para cada problema. La más simple cuenta **cuántas metas faltan**. La más influyente usa la idea de los **problemas relajados** del capítulo 4: resolver una versión fácil del problema y usar su costo como estimación. La relajación clásica es **ignorar las listas de borrar**: si ninguna acción deshiciera nada, los hechos solo se acumularían y alcanzar la meta sería mucho más fácil de calcular.

De esa relajación salen $h_{max}$, que toma el costo de la meta más cara y es admisible, y $h_{add}$, que suma los costos de todas y está mejor informada aunque no sea admisible, propuestas por Blai Bonet y Héctor Geffner en su planificador HSP (1998, publicado en 2001). El planificador FF de Jörg Hoffmann y Bernhard Nebel (2001) refinó la idea extrayendo un plan relajado completo. Hoy, Fast Downward, un sistema de código abierto creado por Malte Helmert en 2006, reúne estas heurísticas y muchas más. En la anomalía de Sussman, el proyecto del curso muestra la diferencia: la búsqueda hacia adelante con anchura expande 10 nodos; A* sin heurística, 15; con «metas que faltan», 6; con $h_{max}$, 4, y con $h_{add}$, 3.

En el día completo de R-1 la diferencia es de otra escala. Aterrizado, el dominio tiene 500 acciones concretas. A* hacia adelante con la heurística de metas que faltan expande unos 38.000 nodos y encuentra en un par de segundos el plan óptimo: 24 acciones y 128 minutos. Primera vuelta: carga los paquetes de D, E y F, los entrega en ese orden y recarga. Segunda vuelta: vuelve al depósito, carga A, B y C, entrega C, recarga de nuevo y termina por B y A antes de volver.

### Práctica (en la terminal): El día de R-1 y la anomalía de Sussman en el código de ejemplo

Vas a correr el planificador STRIPS del proyecto sobre el día completo de entregas y sobre el mundo de bloques, con varias estrategias. Si todavía no lo tienes, descarga y descomprime el proyecto `iacl-ejemplo` (Python 3.11 o más reciente, sin bibliotecas extra; las instrucciones completas están en su `README.md`). Tarda unos segundos.

```
# Windows
cd $HOME\Downloads
Invoke-WebRequest https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip -OutFile iacl-ejemplo.zip
Expand-Archive iacl-ejemplo.zip -DestinationPath . -Force
cd iacl-ejemplo
python -m cap13 --sin-cierre

# macOS y Linux
cd ~/Downloads
curl -LO https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip
unzip -o iacl-ejemplo.zip
cd iacl-ejemplo
python3 -m cap13 --sin-cierre
```

1. En la primera parte, busca cuántas acciones aterrizadas tiene el dominio, cuántos estados expandió A* y el plan de 24 acciones con su costo.
2. En la tabla final, compara los nodos expandidos de cada planificador en la anomalía de Sussman y comprueba que todos dan el mismo plan de tres acciones.
3. Abre `planificacion/bloques.py` y lee el dominio en PDDL simplificado: son dos esquemas de acción y nada más.

**Qué observar:** las heurísticas independientes del dominio reducen los nodos expandidos de 15 (A* sin heurística) a 3 ($h_{add}$) sin que nadie escriba nada específico de bloques, y la regresión expande más que la progresión porque genera metas imposibles. En el día de R-1, el plan respeta la capacidad de tres paquetes y la batería, y pasa dos veces por la recarga: el planificador no sabe qué es una batería, solo encadena precondiciones y efectos.

## Planificación de orden parcial

El plan del día es una secuencia total: cada acción tiene un lugar fijo. Pero muchas veces el orden no importa. Cargar PA antes o después de PB da lo mismo; lo único que importa es que los dos estén cargados antes de salir. Un **plan de orden parcial** (*partial-order plan*) deja sin ordenar lo que no hace falta ordenar, y fija solo las restricciones necesarias.

*Diagrama: **Un plan de orden parcial para dos entregas.** De izquierda a derecha, las acciones de R-1 para llevar PA y PC: dos cargas en paralelo, sin orden entre ellas, después ir a C, entregar PC, ir a A y entregar PA. Las flechas gruesas son vínculos causales: cada una lleva un hecho, como EnRobot(PC), desde la acción que lo produce hasta la que lo necesita. En rojo, una amenaza: la acción «ir de C a A» borra En(C), que necesita «entregar PC». Se resuelve con una restricción de orden (entregar PC antes de irse), que es la flecha punteada.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html#13-diagrama-3))

Un planificador de orden parcial no busca en el espacio de estados, sino en el **espacio de planes** (*plan space*). Empieza con un plan vacío que solo tiene un paso de inicio y uno de meta, y lo va refinando: agrega una acción para lograr una precondición pendiente, registra un **vínculo causal** (*causal link*) que dice «esta acción produce este hecho para aquella» y, si otra acción podría borrar ese hecho en el medio, detecta una **amenaza** (*threat*) y la resuelve ordenando la acción peligrosa antes o después del vínculo. Ese esquema viene de NOAH (Earl Sacerdoti, 1975) y se formalizó en planificadores como SNLP (1991) y UCPOP (1992).

La ventaja es la flexibilidad: un plan de orden parcial dice qué se puede hacer en paralelo, por ejemplo dos robots cargando a la vez, y deja al ejecutor elegir el orden en el momento. La anomalía de Sussman, que derrotaba a los planificadores que lograban una meta por vez, se resuelve con naturalidad: el vínculo causal que protege «C está libre» obliga a bajar C antes de apilar B sobre C. Durante los años noventa, los planificadores más rápidos pasaron a buscar en el espacio de estados con heurísticas, pero las ideas de orden parcial siguen vivas en la planificación con tiempo, en la ejecución flexible de planes y en la explicación de planes a personas.

## Planificación jerárquica: descomponer tareas en subtareas

Nadie planifica su día pensando en cada paso que da. Pensamos en tareas grandes («hacer las compras») que se descomponen en tareas más chicas («ir al mercado», «elegir la fruta», «pagar») hasta llegar a acciones concretas. La **planificación jerárquica** usa la misma idea, en la forma de **redes de tareas jerárquicas** (*hierarchical task networks*, HTN).

*Diagrama: **El día de R-1 como una red de tareas jerárquica.** Arriba, la tarea abstracta «Hacer el día». Un método la descompone en una «Ronda» mientras queden paquetes (aquí, dos) y «Volver al depósito». La primera ronda tiene dos métodos posibles, cada uno con su condición: «Ronda directa», si la batería alcanza, y «Ronda con recarga», si no; el planificador elige el segundo. Abajo, en verde, las acciones primitivas en que termina la descomposición: cargar tres paquetes, ir y entregar tres veces, ir a R y recargar, las mismas acciones del dominio STRIPS. La segunda ronda se descompone de la misma manera.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html#13-diagrama-4))

En un planificador HTN, además de las acciones primitivas hay **tareas compuestas** (*compound tasks*) y **métodos** (*methods*): recetas que dicen cómo descomponer una tarea compuesta en subtareas, con condiciones sobre cuándo se puede usar cada receta. El planificador elige métodos y descompone hasta que solo quedan acciones primitivas, y busca solo cuando hay varios métodos posibles. El conocimiento del experto, «una ronda son hasta tres paquetes y conviene recargar si la batería no alcanza», entra en los métodos y poda enormemente la búsqueda.

El costo es que el planificador ya no es independiente del dominio: alguien tiene que escribir los métodos, y un plan que no se pueda expresar con ellos no se encontrará nunca. Por eso las HTN dominan donde el conocimiento experto existe y el tiempo de respuesta importa. SHOP2, de Dana Nau y su grupo en la Universidad de Maryland, fue uno de los planificadores HTN más usados en investigación y en aplicaciones, y muchos videojuegos planifican el comportamiento de sus personajes con redes de tareas jerárquicas.

## Planificar y actuar en un mundo que cambia: monitoreo y replanificación

La planificación clásica supone un mundo **determinista** y **estático**: nada cambia salvo por las acciones del agente. La ciudad de R-1 no es así. El martes, a las 8 y 20, R-1 salía de F hacia E cuando una grúa averiada cerró la avenida sur, entre los cruces (5, 9) y (6, 9). El plan decía «ir de F a E» por esa calle. ¿Qué hace un robot que sigue un plan cuando el mundo ya no coincide con el plan?

La respuesta es separar planificar de ejecutar y poner en el medio un **monitoreo de la ejecución** (*execution monitoring*). Hay dos niveles:

- **Monitoreo de acciones** (*action monitoring*): antes de ejecutar cada acción, se comprueba que sus precondiciones sigan siendo ciertas. R-1, antes de entrar a cada calle, mira si está abierta.
- **Monitoreo del plan** (*plan monitoring*): se comprueba que el resto del plan todavía pueda llevar a la meta, aunque la acción inmediata sea posible. Detecta antes los problemas, pero cuesta más.

Cuando el monitoreo detecta una falla, el agente **replanifica** (*replanning*): toma el estado actual como nuevo estado inicial y vuelve a llamar al planificador con lo que falta. R-1 recorrió una calle de la avenida, vio la siguiente cerrada y se detuvo en el cruce (5, 9) con 5 niveles de batería. Desde ahí replanificó el resto del día con el mapa actualizado: el plan nuevo empieza con «ir de aquí a E» por otras calles, y todo lo que falta del día cuesta 111 minutos. En total, el día llevó 132 minutos en lugar de los 128 planeados, y todos los paquetes llegaron.

*Diagrama: **El día de R-1 y la calle que se cierra.** El mapa canónico con el plan del día: en azul, la primera vuelta (depósito, D, F, E y recarga); en violeta, la segunda (depósito, C, recarga, B, A y depósito). La X roja grande marca la calle de la avenida sur, entre (5, 9) y (6, 9), que se cierra mientras R-1 va de F a E. El punto naranja es donde se detiene; la línea naranja punteada, el tramo replanificado hasta E. A la derecha, el ciclo de ejecución: planificar, ejecutar un paso, monitorear las precondiciones del siguiente y, si fallan, replanificar desde el estado actual.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html#13-diagrama-5))

> **Laboratorio interactivo: Cierra una calle a mitad del plan y mira cómo el robot replanifica**
>
> Pulsa «Ejecutar» y mira a R-1 recorrer el plan del día calle por calle, con su batería y el reloj. Haz clic en cualquier calle del mapa para cerrarla, antes o durante el recorrido: cuando R-1 llega a una calle cerrada se detiene, replanifica todo lo que falta desde donde está y sigue con el plan nuevo. El botón del escenario repite el cierre de la avenida sur del texto.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html#13-lab-3

Hay una sutileza que el laboratorio muestra bien: replanificar todo desde cero es lo más simple y lo más seguro, pero no siempre lo más rápido. Las alternativas son **reparar el plan** (*plan repair*), cambiando solo la parte afectada, o tener **planes contingentes** (*contingency plans*) preparados para las fallas previsibles. En el otro extremo están los entornos tan inciertos que conviene no planificar de punta a punta, sino decidir paso a paso con una política, como los MDP del capítulo 12. Muchos robots reales combinan las dos cosas: un planificador para el día y un controlador reactivo para los segundos.

### Práctica (en la terminal): La calle que se cierra, en el código de ejemplo

Vas a ejecutar el día de R-1 con vigilancia: a mitad del recorrido se cierra una calle y el robot replanifica. Entra a la carpeta `iacl-ejemplo` de la práctica anterior.

```
# Windows
python -m cap13
python -m cap13 --cerrar-en 2 --despues-de 3

# macOS y Linux
python3 -m cap13
python3 -m cap13 --cerrar-en 2 --despues-de 3
```

1. En la primera corrida, busca en la ejecución con vigilancia el momento en que se cierra la calle, el cruce donde R-1 se detiene y su batería.
2. Compara el costo del plan original con el tiempo real del día.
3. En la segunda corrida, el cierre cae durante el segundo movimiento, después de tres calles: ¿qué calle se cierra y desde dónde replanifica?

**Qué observar:** R-1 no sigue ciegamente el plan: antes de cada calle comprueba la precondición «la calle está abierta». En la primera corrida se cierra (5, 9)-(6, 9), R-1 replanifica desde (5, 9) con batería 5 y el día termina en 132 minutos en lugar de 128. En la segunda se cierra (1, 9)-(2, 9) mientras va de D a F y replanifica desde (1, 9). En los dos casos el plan nuevo conserva casi igual la segunda vuelta: replanificar desde cero no significa que todo cambie.

## Planificación con tiempo y recursos

El plan de R-1 trata el tiempo de forma muy simple: cada acción cuesta unos minutos y se ejecutan una detrás de otra. Los problemas reales tienen **acciones con duración** que pueden solaparse, **plazos** (el cliente de C espera hasta las 10), y **recursos** que se consumen y se reponen: batería, combustible, espacio en el vehículo, horas de un técnico. La batería de R-1 ya es un recurso, y el proyecto la modela de la manera más tosca posible: niveles discretos de 5 minutos, con una acción distinta para cada nivel. Por eso el dominio tiene 500 acciones aterrizadas.

*Diagrama: **El día de R-1 en el tiempo.** Arriba, un diagrama de Gantt: cada barra es una acción del plan, con su inicio y su duración en minutos, de 0 a 128; los colores separan cargar, ir, entregar y recargar. Abajo, la batería en niveles de 5 minutos: baja con cada trayecto y sube a 10 en cada recarga. Las dos recargas caen justo antes de que la batería deje de alcanzar para el trayecto siguiente: el planificador las ubicó porque sin ellas las precondiciones de los movimientos no se cumplían.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html#13-diagrama-6))

PDDL 2.1, de 2003, agregó al lenguaje **fluentes numéricos** (*numeric fluents*), variables con valores numéricos como `(bateria r1)`, y **acciones durativas** (*durative actions*), con condiciones al inicio, durante y al final. Con ellos, la batería es un número que baja y sube, no diez hechos distintos. Del lado de la investigación de operaciones, el **cronograma** (*scheduling*) se ocupa de asignar tareas ya decididas a recursos y momentos, con métodos como la ruta crítica o la programación con restricciones del capítulo 7. Los sistemas reales suelen separar los dos trabajos: planificar decide **qué** hacer, el cronograma decide **cuándo** y **con qué**. Esa separación está a fondo en [Investigación de operaciones](https://aaramirez.github.io/investigacion-de-operaciones/temario.html).

Donde estas ideas trabajan a diario es en el espacio. En 1999, el sistema Remote Agent de la NASA controló durante varios días la sonda Deep Space 1 sin intervención humana: un planificador con tiempo y recursos armaba el plan, un ejecutor lo seguía y un módulo de diagnóstico detectaba fallas y pedía replanificar. Fue la primera vez que una inteligencia artificial planificó y controló una nave en vuelo.

> **Un caso real.** Los videojuegos son uno de los usos más visibles de la planificación clásica. En F.E.A.R. (2005), los soldados enemigos no seguían guiones fijos: cada uno tenía metas (eliminar al jugador, cubrirse, no morir) y un planificador al estilo STRIPS que armaba con A* una secuencia de acciones (correr a una cobertura, recargar, flanquear, tirar una granada) según la situación. El diseñador Jeff Orkin llamó a la técnica GOAP (*Goal-Oriented Action Planning*, planificación de acciones orientada a metas). Como cada acción declaraba sus precondiciones y efectos, agregar un comportamiento nuevo era agregar una acción, no reescribir una máquina de estados. Muchos juegos posteriores adoptaron GOAP o planificadores HTN para sus personajes.

> **En la práctica.** **El dominio vive en un archivo.** Inés dejó el dominio del día de R-1 en un archivo de texto, separado del código del planificador. Cuando operaciones decidió que el robot podía llevar cuatro paquetes en lugar de tres, no tocó el planificador: cambió la capacidad en el dominio y el plan pasó a dos vueltas más largas. Cuando la empresa agregó un segundo punto de recarga, agregó un lugar. Y cuando un cliente pidió que su paquete se entregara antes que los demás, agregó una precondición. El planificador nunca supo de qué empresa se trataba. Lo que sí pidió Inés fue una regla de operación: ningún plan sale a la calle sin pasar por el verificador, que lo recorre paso a paso y comprueba cada precondición. Esa regla vuelve en el capítulo 14, cuando el plan lo propone un modelo de lenguaje.

## La idea clave

Planificar es encontrar una secuencia de acciones que lleve de un estado inicial a una meta, cuando el estado tiene muchas partes. La planificación clásica describe cada acción por sus **precondiciones** y sus **efectos** (lo que agrega y lo que borra), en STRIPS o en PDDL, y deja que un planificador genérico arme y recorra el espacio, hacia adelante desde el estado inicial o hacia atrás desde la meta, guiado por heurísticas que se calculan solas a partir de la descripción, como ignorar las listas de borrar. Los planes de orden parcial fijan solo el orden necesario, las redes de tareas jerárquicas aprovechan el conocimiento experto para descomponer, y el monitoreo con replanificación permite actuar en un mundo que cambia. Como el conocimiento está en la descripción y no en el algoritmo, un mismo planificador sirve para cualquier dominio.

## Pruébate

### Pruébate

- **¿Qué tres listas describen una acción STRIPS y cómo se calcula el estado siguiente?**
  Respuesta: Precondiciones, lista de agregar y lista de borrar. Si las precondiciones están en el estado s, el estado siguiente es (s − borrar) ∪ agregar; lo demás no cambia.
- **¿Cómo resuelve STRIPS el problema del marco?**
  Respuesta: Con la suposición de que todo lo que una acción no menciona en sus listas sigue igual, y con la suposición del mundo cerrado: lo que no está en el estado es falso.
- **¿Cuándo es relevante una acción para una meta en la planificación hacia atrás?**
  Respuesta: Cuando agrega al menos un hecho de la meta y no borra ninguno. La meta anterior es (meta − agregar) ∪ precondiciones.
- **¿Por qué ignorar las listas de borrar da una buena heurística?**
  Respuesta: Porque el problema relajado es mucho más fácil (los hechos solo se acumulan) y su costo nunca supera al del problema real si se toma el máximo, así que estima la distancia a la meta sin que nadie la diseñe para cada dominio.
- **¿Qué es una amenaza en un plan de orden parcial y cómo se resuelve?**
  Respuesta: Una acción que podría ejecutarse entre las dos puntas de un vínculo causal y borrar el hecho que ese vínculo protege. Se resuelve ordenándola antes del productor o después del consumidor.
- **¿Qué hace R-1 cuando encuentra cerrada la calle siguiente?**
  Respuesta: El monitoreo detecta que falla la precondición de la acción. R-1 toma el cruce donde está y la batería que le queda como nuevo estado inicial, y replanifica todo lo que falta con el mapa actualizado.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es Graphplan y qué estructura construye para estimar qué hechos se pueden lograr en cada paso?
   Pista: busca «Graphplan Blum Furst 1995 planning graph».
2. ¿Cómo se puede convertir un problema de planificación en un problema SAT, y quién lo propuso?
   Pista: busca «SATPLAN Kautz Selman planning as satisfiability».
3. ¿Qué son los «landmarks» de un problema de planificación y por qué los usa el planificador LAMA?
   Pista: busca «landmarks planning LAMA Richter Westphal».
4. ¿Qué cambia en la planificación cuando las acciones tienen efectos inciertos y el agente no ve todo el estado?
   Pista: busca «planificación conformante y contingente».
5. ¿Qué es PDDL+ y qué tipo de procesos permite describir que PDDL 2.1 no?
   Pista: busca «PDDL+ procesos y eventos Fox Long».

## Para saber más

### Para saber más

- [STRIPS: A New Approach to the Application of Theorem Proving to Problem Solving](https://ai.stanford.edu/users/nilsson/OnlinePubs-Nils/PublishedPapers/strips.pdf) · el artículo original de Fikes y Nilsson (1971), en inglés
- [Planning.wiki](https://planning.wiki/) · guía de PDDL y de sus versiones, con ejemplos, en inglés
- [Planning.Domains: editor de PDDL](https://editor.planning.domains/) · editor en el navegador con dominios de las competencias de planificación, en inglés
- [Fast Downward](https://www.fast-downward.org/) · el planificador de código abierto que reúne las heurísticas del capítulo, en inglés
- [Shakey the Robot](https://www.sri.com/hoi/shakey-the-robot/) · la historia del robot para el que se inventó STRIPS, en inglés
