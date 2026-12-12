---
titulo: "Problemas de satisfacción de restricciones"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 07 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Problemas de satisfacción de restricciones

*R-1 ya sabe buscar rutas y competir con Veloz. Ahora tiene que cumplir horarios: seis entregas, cuatro franjas y clientes que solo reciben a ciertas horas. Este capítulo enseña a describir un problema por sus variables y sus restricciones, a buscar con vuelta atrás, a elegir bien qué probar primero y a propagar restricciones hasta que el problema se resuelve casi solo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html.

## Formular un CSP: variables, dominios y restricciones

Cada mañana, Inés Calderón recibe la lista de entregas del día de R-1: seis paquetes para los puntos A a F de la ciudad. El robot trabaja de 9 a 13 y el día se divide en cuatro **franjas** de una hora. El cliente de A solo puede recibir antes de las 11; el de F, solo de 12 a 13; el paquete de E sale del mismo cliente que recibe en C, así que C va antes que E; y dos entregas pueden compartir franja solo si están cerca, porque si no R-1 no llega a las dos en una hora. Inés necesita una franja para cada entrega que cumpla todo eso a la vez.

El A* del capítulo 4 no sirve de mucho aquí. No hay un camino que importe ni un costo que minimizar: hay que encontrar una combinación de valores que no viole ninguna regla. Y la estructura del problema, qué reglas hay entre qué entregas, es justamente lo que permite resolverlo rápido. Para aprovecharla hace falta escribirlo de otra manera.

> **Imagínalo así.** Piensa en armar las mesas de una boda. Cada invitado tiene que quedar en una mesa (esa es su variable, y las mesas posibles, su dominio). Hay reglas: los novios en la mesa principal, la tía Rosa lejos del tío Julio, los niños juntos. No importa en qué orden sientes a la gente; importa que al final nadie esté en una mesa prohibida. Y si sientas primero a los invitados con más reglas, casi no tienes que deshacer nada.

Un **problema de satisfacción de restricciones** (*constraint satisfaction problem*, CSP) tiene tres partes:

- Un conjunto de **variables** (*variables*) $X_1, \dots, X_n$: aquí, las entregas A, B, C, D, E y F.
- Un **dominio** (*domain*) para cada variable, el conjunto de valores que puede tomar: las franjas 09-10, 10-11, 11-12 y 12-13.
- Un conjunto de **restricciones** (*constraints*), cada una sobre algunas variables, que dicen qué combinaciones de valores se permiten: «C antes que E».

Asignar valores a algunas variables es una **asignación** (*assignment*). Es **consistente** (*consistent*) si no viola ninguna restricción y **completa** (*complete*) si le da valor a todas las variables. Una **solución** es una asignación consistente y completa.

Las restricciones se clasifican por cuántas variables tocan. Una **restricción unaria** (*unary constraint*) toca una sola: «F solo de 12 a 13». Una **restricción binaria** (*binary constraint*) relaciona dos: «C antes que E». Una **restricción global** (*global constraint*) toca un número cualquiera, como «todas distintas» (*Alldiff*), que pide que un grupo de variables tome valores diferentes. Con restricciones binarias, el problema se dibuja como un **grafo de restricciones** (*constraint graph*): un nodo por variable y una arista por cada restricción entre dos variables.

*Diagrama: **Las franjas de R-1 como CSP.** A la izquierda, el mapa canónico de la ciudad con el depósito (cuadro ámbar), los seis puntos de entrega y las calles cerradas (×). A la derecha, el grafo de restricciones: un nodo por entrega, con su dominio al lado (la hora de inicio de las franjas en que el cliente puede recibir). Las aristas grises unen entregas que están a más de 12 minutos de ruta y no pueden compartir franja; la arista morada con flecha es la restricción de orden, C antes que E. A y B no están unidas porque están a 7 minutos: pueden ir juntas.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html#07-diagrama-1))

La formulación paga de inmediato. Una búsqueda ciega probaría las $4^6 = 4.096$ combinaciones de franjas. Si antes de buscar se aplican las restricciones unarias, cada entrega queda solo con las franjas que su cliente acepta: A tiene 2, B 4, C 2, D 2, E 3 y F 1, y quedan $2 \cdot 4 \cdot 2 \cdot 2 \cdot 3 \cdot 1 = 192$ combinaciones. Y eso es solo el comienzo de lo que la propagación puede hacer.

## Ejemplos: coloreo de mapas, sudoku y turnos de entrega

Tres problemas recorren el capítulo, y los tres tienen la misma forma.

**Coloreo de mapas.** R-1 y los robots de prueba de Reparto Ejemplo se comunican por radio. Inés dividió la ciudad en siete zonas: Noroeste (NO), Noreste (NE), Oeste (O), Centro (C), Este (E), Suroeste (SO) y Sureste (SE). Tiene tres canales, y dos zonas vecinas no pueden usar el mismo, porque las señales se pisan. Es el **coloreo de mapas** (*map coloring*): variables, las zonas; dominio, los tres canales (dibujados como rojo, verde y azul); una restricción «distinto» por cada par de zonas que comparten un borde. La asignación de frecuencias en redes de radio y celulares es, en el fondo, este mismo problema. El ejemplo clásico de los libros es el mapa de Australia con sus siete estados y territorios; el código del curso lo trae listo.

*Diagrama: **Las siete zonas de radio y su grafo.** A la izquierda, la cuadrícula de 10 × 10 cruces dividida en siete zonas, cada una con su sigla. A la derecha, el grafo de restricciones: el Centro toca a las otras seis zonas, y las seis de afuera forman un anillo (NO, NE, E, SE, SO, O), donde cada una toca a sus dos vecinas. Con tres canales hay solución: el Centro usa uno y el anillo alterna los otros dos. Con dos canales no la hay, porque el Centro y dos vecinas del anillo que se tocan forman un triángulo.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html#07-diagrama-2))

**Sudoku.** Una cuadrícula de 9 × 9 con algunas cifras dadas. Hay 81 variables, una por casilla; el dominio de cada casilla vacía es {1, …, 9} y el de una casilla dada, la cifra que trae. Las restricciones son 27 «todas distintas»: 9 filas, 9 columnas y 9 cajas de 3 × 3. Escrito con restricciones binarias, cada casilla tiene 20 **pares** (*peers*), las casillas que comparten con ella fila, columna o caja, y en total hay 810 restricciones «distinto». El código del curso trae los dos del ensayo de Peter Norvig sobre el sudoku: uno fácil, el primero del problema 96 de Project Euler, con 32 cifras dadas, y uno difícil, con solo 17.

**Turnos de entrega.** El problema de Inés. Las restricciones vienen del mapa canónico y de los clientes:

| Entrega | Puede recibir | Restricciones con otras entregas |
|---|---|---|
| A | 09-10, 10-11 | lejos de D, E y F (13, 17 y 19 min) |
| B | todo el día | lejos de D y F (20 y 14 min) |
| C | 10-11, 11-12 | antes que E; lejos de D y F (14 y 15 min) |
| D | 11-12, 12-13 | lejos de A, B, C y E |
| E | 09-10, 10-11, 11-12 | después de C; lejos de A y D |
| F | 12-13 | lejos de A, B y C |

«Lejos» significa más de 12 minutos por la ruta más barata del mapa, con sus calles cerradas. Es un problema de **programación de horarios** (*scheduling*) en miniatura. Los de verdad, como los turnos de un hospital, el calendario de una liga deportiva o los horarios de una universidad, tienen miles de variables y restricciones globales de capacidad y de tiempo, pero la forma es la misma.

## Búsqueda con vuelta atrás (*backtracking*)

La forma más directa de resolver un CSP es buscar, como en el capítulo 3, en un árbol donde cada nivel asigna una variable más. Pero un CSP tiene una propiedad que conviene aprovechar: el orden en que se asignan las variables no cambia el resultado. Da lo mismo asignar primero A y después B que al revés. Así que en cada nivel basta con elegir **una** variable y probar sus valores. Esa es la **búsqueda con vuelta atrás** (*backtracking search*): una búsqueda en profundidad que asigna una variable por vez, revisa las restricciones en cuanto puede y, si una variable se queda sin valores legales, vuelve atrás y cambia la anterior.

```
función vuelta_atrás(asignación):
    si la asignación está completa: devolver asignación
    var = elegir una variable sin asignar
    para cada valor en ordenar(dominio de var):
        si valor es consistente con la asignación:
            agregar var = valor
            inferencias = propagar(var, valor)        # opcional: ver más abajo
            si las inferencias no vaciaron ningún dominio:
                resultado = vuelta_atrás(asignación)
                si resultado no es fallo: devolver resultado
            quitar var = valor y las inferencias      # el «retroceso»
    devolver fallo
```

El algoritmo tiene tres puntos donde se puede ser más listo: qué variable elegir, en qué orden probar sus valores y qué deducir después de cada asignación. Sin ninguna de esas mejoras, la vuelta atrás ya es mucho mejor que generar todas las combinaciones, porque descarta una rama entera en cuanto viola una restricción. Pero puede ser muy torpe.

*Diagrama: **La vuelta atrás en las zonas de radio, en el orden en que Inés las anotó.** El árbol asigna NO, SE, NE, O, E, SO y C, en ese orden, probando rojo, verde y azul. Con NO = rojo y SE = rojo (dos zonas opuestas del anillo, que no se tocan), el subárbol sombreado se recorre entero sin encontrar nada: cada rama muere cuando el Centro se queda sin canal, cinco niveles más abajo del error. Tras 14 asignaciones y 15 retrocesos inútiles, la búsqueda vuelve a SE, prueba verde y llega a la solución en una línea recta. En total, 22 asignaciones.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html#07-diagrama-3))

La figura muestra el defecto típico. El error estuvo en el segundo nivel: con NO y SE del mismo color, el anillo de seis zonas no se puede pintar con los dos canales que deja libres el Centro. Pero la búsqueda lo descubre recién al llegar al Centro, en el último nivel, y retrocede de a un paso, probando una y otra vez combinaciones de las zonas intermedias que no tenían la culpa. Ese ir y venir inútil se llama *thrashing* (sacudirse en vano). Hay variantes que saltan directo a la variable culpable, como el **salto atrás dirigido por conflictos** (*conflict-directed backjumping*), pero la mejor defensa es elegir bien y propagar.

## Heurísticas: variable más restringida y valor menos restrictivo

**¿Qué variable elegir?** La regla que más ayuda es la de los **mínimos valores restantes** (*minimum remaining values*, MRV), también llamada **variable más restringida** (*most constrained variable*) o «falla primero»: elegir la variable que tiene menos valores legales. Si alguna se quedó sin valores, MRV la elige de inmediato y el fallo aparece ya, no seis niveles más abajo. Si hay empate (al principio todas tienen los tres canales), se desempata con la **heurística de grado** (*degree heuristic*): la variable que participa en más restricciones con variables sin asignar. En las zonas de radio, el grado elige primero el Centro, que toca a seis zonas. Después de fijar una zona del anillo, MRV elige siempre una vecina que quedó con un solo canal libre, y la vuelta atrás llega a la solución con **7 asignaciones y ningún retroceso**.

**¿En qué orden probar los valores?** Aquí la lógica se invierte. Para la variable hay que fallar pronto; para el valor, conviene acertar. La heurística del **valor menos restrictivo** (*least constraining value*, LCV) prueba primero el valor que deja más opciones a los vecinos sin asignar. Si solo se busca una solución, conviene probar primero lo que tiene más chances de funcionar.

> **Imagínalo así.** Cuando armas un rompecabezas, empiezas por la pieza que solo encaja en un lugar (variable más restringida): si no encaja, lo sabes ya. Pero cuando dudas entre dos lugares para una pieza, la pones donde menos estorbe a las que faltan (valor menos restrictivo).

En el sudoku difícil, la diferencia es enorme. La vuelta atrás que toma las casillas en orden de lectura, con verificación hacia adelante (la sección siguiente), pasa de 50.000 asignaciones sin terminar, el tope que usa la práctica. Con MRV, termina con 2.107 asignaciones. Elegir bien la variable es, muchas veces, la mitad del trabajo.

## Propagación: verificación hacia adelante y consistencia de arcos (AC-3)

Buscar es caro. **Propagar** (*constraint propagation*) es deducir, antes de buscar o después de cada asignación, qué valores ya no pueden formar parte de una solución, y tacharlos del dominio. Cada valor tachado es una rama que la búsqueda nunca tendrá que recorrer.

La forma más sencilla es la **verificación hacia adelante** (*forward checking*), que Robert Haralick y Gordon Elliott analizaron en 1980: cada vez que se asigna una variable, se tachan los valores incompatibles en los dominios de sus vecinos sin asignar. Si algún dominio queda vacío, la asignación ya no tiene futuro y se retrocede de inmediato. En las zonas de radio con el orden de Inés, la verificación hacia adelante baja de 22 asignaciones y 15 retrocesos a 16 y 9.

La verificación hacia adelante solo mira una arista: la que une la variable recién asignada con cada vecino. No se da cuenta de que dos vecinos sin asignar se han quedado, entre los dos, sin opciones. Para eso hace falta una idea más fuerte, la **consistencia de arcos** (*arc consistency*). Un **arco** (*arc*) es una restricción binaria vista en un sentido: el arco (X, Y) es **consistente** si para cada valor de X hay al menos un valor de Y compatible con él. Si algún valor de X no tiene pareja en Y, se tacha.

El algoritmo **AC-3**, que Alan Mackworth publicó en 1977, hace consistentes todos los arcos de un CSP con una cola:

1. Poner en la cola todos los arcos del problema, en los dos sentidos.
2. Sacar un arco (X, Y) y **revisarlo**: tachar de X los valores sin pareja en Y.
3. Si se tachó algo, volver a poner en la cola los arcos (Z, X) de los otros vecinos Z de X, porque al achicarse el dominio de X, puede que algún valor de Z haya perdido su pareja.
4. Si un dominio queda vacío, el problema no tiene solución. Si la cola se vacía, todos los arcos son consistentes.

*Diagrama: **AC-3, paso a paso.** El ciclo de la cola de arcos: sacar un arco (X, Y); revisar, tachando de X los valores sin pareja en Y; si se tachó algo y el dominio quedó vacío, no hay solución; si se tachó algo y quedan valores, volver a encolar los arcos (Z, X) de los vecinos de X; si no se tachó nada, seguir con el siguiente arco. Abajo, un ejemplo con las franjas y la restricción «C antes que E»: el arco (C, E) tacha 11-12 de C, porque E no tiene ninguna franja posterior; el arco (E, C) tacha 09-10 y 10-11 de E, porque ninguna franja de C es anterior a ellas.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html#07-diagrama-4))

Con $c$ restricciones binarias y dominios de hasta $d$ valores, AC-3 tarda en el peor caso $O(c\,d^3)$: cada arco puede volver a la cola hasta $d$ veces y revisarlo cuesta $d^2$. Es barato comparado con buscar.

Mira lo que hace AC-3 con las franjas de R-1, sin asignar nada todavía. F solo puede ir a las 12-13 y está lejos de B, así que B pierde esa franja. El orden «C antes que E» deja a C sin 11-12 y a E sin 09-10 ni 10-11. Con E fijo en 11-12, D, que está lejos de E, pierde esa franja. Arco tras arco, la cola termina así: **C en 10-11, E en 11-12, D en 12-13 y F en 12-13**, cuatro entregas resueltas sin buscar, y solo A (09-10 o 10-11) y B (09-10, 10-11 u 11-12) con alternativas. Las 192 combinaciones quedaron en 6, y todas son soluciones.

En el sudoku fácil pasa algo más llamativo. La vuelta atrás sola, en orden y sin propagar, necesita 997.550 asignaciones para resolverlo; AC-3 solo, sin buscar, deja las 81 casillas con un único valor posible. En el difícil no deduce nada nuevo y hace falta buscar. Combinar las dos cosas, correr AC-3 después de cada asignación de la vuelta atrás, se llama **mantener la consistencia de arcos** (*maintaining arc consistency*, MAC). En el sudoku difícil, MAC con MRV baja de 2.107 a 1.096 asignaciones.

> **Laboratorio interactivo: Colorea un mapa con vuelta atrás y con AC-3: mira cómo se tachan valores de los dominios en cada paso**
>
> Elige el método y pulsa «Un paso» para ver cada asignación, cada valor tachado y cada retroceso. Empieza con «Vuelta atrás sola» en el orden de Inés y cuenta los retrocesos; después prueba «Con verificación hacia adelante» y «Con AC-3 (MAC)». Activa «MRV y grado» para ver por qué el Centro va primero. Por último, deja solo dos canales: ¿AC-3 se da cuenta de que no hay solución antes de buscar?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html#07-lab-1

> **Laboratorio interactivo: Sudoku con propagación: activa o apaga cada heurística y cuenta los retrocesos**
>
> Elige el sudoku fácil o el difícil y combina las opciones: elegir la casilla en orden o con MRV, y propagar con nada, con verificación hacia adelante o con AC-3 después de cada asignación (MAC). Pulsa «Resolver» y compara asignaciones y retrocesos. Pulsa «Solo AC-3» para ver cuánto resuelve la propagación sin buscar: en azul las casillas que dedujo. La vuelta atrás sola se rinde a las 50.000 asignaciones, como en la práctica.
>
> Cada corrida se agrega a la tabla para que compares.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html#07-lab-2

### Práctica (en la terminal): Sudoku y franjas con el código del curso

Vas a resolver los dos sudokus y las franjas de R-1 con el módulo `csp` del proyecto de ejemplo y a comparar cuántas asignaciones necesita cada combinación de heurísticas e inferencias. Si ya lo tienes del [capítulo 1](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html), entra a la carpeta `iacl-ejemplo` y activa su entorno virtual; si no, estos comandos lo descargan, lo descomprimen y crean el entorno (necesitas Python 3.11 o más nuevo; el proyecto solo usa la biblioteca estándar):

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

1. Corre la práctica del capítulo (tarda unos 15 segundos). Compara la vuelta atrás con cada combinación de heurística e inferencia en los dos sudokus, colorea el mapa de Australia, asigna las franjas de R-1 y corre mínimos conflictos:

```
# Windows
python -m cap07

# macOS y Linux
python3 -m cap07
```

2. Si tienes medio minuto, deja que la vuelta atrás sin ninguna ayuda termine el sudoku fácil:

```
# Windows
python -m cap07 --lento

# macOS y Linux
python3 -m cap07 --lento
```

**Qué observar:** en el sudoku fácil, AC-3 solo pasa de 32 casillas dadas a 81, y la vuelta atrás sin ayuda necesita 997 550 asignaciones (el programa separa los miles con un espacio). En el difícil, la vuelta atrás en orden se rinde a las 50 000 asignaciones; con MRV y verificación hacia adelante termina en 2 107, y con MRV y MAC en 1 096. En las franjas, la solución es A 09-10, B 09-10, C 10-11, D 12-13, E 11-12 y F 12-13: C, D, E y F son las que AC-3 fija antes de buscar. Son las mismas cifras de este capítulo, porque el código es determinista.

## Búsqueda local para CSP: mínimos conflictos

La vuelta atrás construye la solución pieza por pieza. Hay otra manera, que viene de la búsqueda local del [capítulo 5](https://aaramirez.github.io/inteligencia-artificial/05-busqueda-local.html): empezar con una asignación **completa**, aunque viole restricciones, e irla arreglando. El algoritmo de **mínimos conflictos** (*min-conflicts*) repite un paso muy simple: elegir al azar una variable que esté en conflicto y darle el valor que provoca menos conflictos con las demás, desempatando al azar.

*Diagrama: **Mínimos conflictos en las 8 reinas.** Tres tableros seguidos (reinas rojas: en conflicto; verdes: libres). En el primero hay 5 pares de reinas que se atacan; se elige al azar una reina en conflicto, la de la columna 8, y en su columna se anota cuántos ataques tendría en cada fila: el mínimo es 0, en la fila 4. En el segundo quedan 2 pares; se elige la reina de la columna 7, cuyo mínimo también es 0, en la fila 2. En el tercero ninguna reina ataca a otra. No se construyó la solución: se reparó.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html#07-diagrama-5))

Lo sorprendente es lo bien que funciona en algunos problemas. Steven Minton y sus colegas mostraron en 1992 que mínimos conflictos resuelve el problema de las $n$ reinas con un millón de reinas en un promedio de unos 50 pasos, casi sin importar $n$: las soluciones están tan densamente repartidas que casi cualquier asignación tiene una cerca. El mismo método se usó para programar las observaciones del telescopio espacial Hubble.

Mínimos conflictos tiene otra virtud práctica: sirve para **reparar** un plan. Si a mitad del día una calle se cierra y una franja deja de servir, no hace falta resolver todo de nuevo: se parte del horario que ya existía y se arreglan solo las entregas en conflicto, con los menores cambios posibles. Sus debilidades son las de toda búsqueda local: puede atascarse en una meseta y, si el problema no tiene solución, nunca lo sabrá.

> **Laboratorio interactivo: Asigna franjas de entrega al robot con restricciones de horario y mira qué restricción provoca cada conflicto**
>
> Elige una franja para cada entrega con los menús y mira el mapa y la lista de conflictos: cada línea roja une dos entregas que chocan, y la lectura dice qué restricción violan (cliente no disponible, orden C antes que E o demasiado lejos para la misma franja). Después pulsa «Mínimos conflictos: un paso» varias veces desde una asignación al azar, o «Propagar (AC-3)» para ver qué franjas se tachan solas. ¿Cuántas soluciones distintas encuentras?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html#07-lab-3

## La estructura del problema: árboles y descomposición

La última idea del capítulo es mirar la forma del grafo de restricciones antes de buscar, porque a veces dice cuánto va a costar.

La primera observación es trivial pero útil: si el grafo tiene **componentes independientes** (*independent subproblems*), grupos de variables sin restricciones entre ellos, cada grupo se resuelve por separado. Un problema de 80 variables que se parte en cuatro de 20 con dos valores cada una pasa de $2^{80}$ combinaciones a $4 \cdot 2^{20}$.

La segunda es más profunda: si el grafo de restricciones es un **árbol** (*tree-structured CSP*), sin ciclos, el problema se resuelve en tiempo $O(n\,d^2)$, lineal en el número de variables. El método:

1. Elegir una variable como raíz y ordenar las demás de modo que cada una aparezca después de su padre (un **orden topológico**).
2. Recorrer de las hojas a la raíz haciendo consistente el arco de cada padre hacia su hijo: tachar del padre los valores sin pareja en el hijo.
3. Recorrer de la raíz a las hojas asignando a cada variable cualquier valor compatible con el de su padre. Gracias al paso 2, siempre hay uno, y nunca hace falta retroceder.

*Diagrama: **Cuando el grafo es casi un árbol.** A la izquierda, el grafo de las zonas de radio: el Centro está unido a todas y el anillo de afuera tiene un ciclo. En el medio, el Centro como **conjunto de corte de ciclos** (*cycle cutset*): si se fija su canal, lo que queda es un anillo sin el Centro. Si se fija también NO, lo que queda es una cadena (NE, E, SE, SO, O), que es un árbol. A la derecha, la cadena ordenada de la raíz a las hojas, con las flechas de consistencia de arcos de las hojas hacia la raíz y la asignación de la raíz hacia las hojas, sin retrocesos.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html#07-diagrama-6))

Los grafos de verdad casi nunca son árboles, pero muchos lo son «casi». Dos técnicas aprovechan eso. El **condicionamiento por corte** (*cutset conditioning*) elige un conjunto pequeño de variables cuya eliminación deja un árbol, prueba cada combinación de valores para ellas y resuelve el árbol que queda; si el corte tiene $c$ variables, el costo es $O(d^c \cdot (n-c)\,d^2)$. La **descomposición en árbol** (*tree decomposition*) agrupa las variables en bolsas que, vistas como nodos, forman un árbol; el tamaño de la bolsa más grande, menos uno, se llama **ancho de árbol** (*treewidth*) y mide qué tan difícil es el problema.

Hoy, estas ideas viven dentro de los **resolutores de restricciones** (*constraint solvers*), programas que reciben un modelo con variables y restricciones y combinan propagación, heurísticas de elección y búsqueda. Entre los públicos y gratuitos están CP-SAT, de Google OR-Tools, MiniZinc (un lenguaje de modelado con varios resolutores detrás), Choco y Gecode. Se usan para turnos de personal, horarios escolares, ensamblaje de pedidos, configuradores de productos y diseño de circuitos. Los métodos con números, la programación lineal y la entera, se estudian en [Investigación de operaciones](https://aaramirez.github.io/investigacion-de-operaciones/temario.html), y la satisfacibilidad booleana (SAT), que es un CSP con dominios de dos valores, en [Lógica simbólica](https://aaramirez.github.io/logica-simbolica/temario.html).

> **Un caso real.** El sitio de Peter Norvig, director de investigación de Google durante años y coautor del libro de referencia de la materia, tiene un ensayo clásico, «Solving Every Sudoku Puzzle», que resuelve cualquier sudoku con un programa de una página. Usa exactamente las dos ideas de este capítulo: propagación de restricciones (si una casilla tiene un solo valor posible, tacharlo de sus pares; si una unidad tiene un solo lugar para una cifra, ponerla ahí) y búsqueda con vuelta atrás que elige primero la casilla con menos valores posibles, es decir, MRV. El sudoku difícil del código de este curso viene de su colección. El ensayo muestra también lo que no funciona y cuánto tarda cada caso, y es uno de los mejores ejemplos de cómo un problema bien formulado se resuelve casi solo.

> **En la práctica.** **El horario de cada mañana.** Inés dejó de armar el horario de R-1 a mano. El sistema arma el CSP con las entregas del día, las ventanas de los clientes y las distancias del mapa, corre AC-3 y casi siempre quedan solo dos o tres entregas por decidir, que la vuelta atrás con MRV resuelve al instante. Cuando AC-3 vacía un dominio, el sistema no se queda callado: muestra qué restricciones dejaron sin franjas a esa entrega, y la persona de atención al cliente llama para mover una ventana. Y si a media mañana se cierra una calle, mínimos conflictos repara el horario cambiando lo mínimo. «Lo que más me sirvió», dice Inés, «no fue el algoritmo, sino escribir las reglas como restricciones: ahora cualquiera las lee».

## La idea clave

Un CSP describe un problema por sus variables, sus dominios y sus restricciones, y deja de lado el camino. La vuelta atrás asigna una variable por vez y retrocede al primer conflicto, y mejora muchísimo con dos heurísticas: elegir la variable con menos valores restantes y probar primero el valor que menos restringe. La propagación tacha valores imposibles antes de buscar: la verificación hacia adelante mira los vecinos de cada asignación y AC-3 hace consistentes todos los arcos. En las franjas de R-1, AC-3 fija cuatro de las seis entregas sin buscar; en el sudoku fácil, las 81 casillas. Mínimos conflictos repara asignaciones completas y sirve para replanificar. Si el grafo de restricciones es un árbol, el problema se resuelve sin retrocesos. Propagar restricciones poda el espacio antes de buscar: muchas veces resuelve el problema casi solo.

## Pruébate

### Pruébate

- **¿Cuáles son las tres partes de un CSP?**
  Respuesta: Las variables, el dominio de cada variable (los valores que puede tomar) y las restricciones, que dicen qué combinaciones de valores se permiten.
- **¿Por qué la vuelta atrás asigna una sola variable por nivel del árbol?**
  Respuesta: Porque en un CSP el orden de las asignaciones no cambia el resultado: basta con elegir una variable en cada nivel y probar sus valores, y el árbol queda mucho más chico.
- **¿Qué hace la heurística MRV y por qué ayuda?**
  Respuesta: Elige la variable con menos valores legales. Si alguna está por quedarse sin valores, la elige primero y el fallo se detecta enseguida, en lugar de varios niveles más abajo.
- **¿Qué diferencia hay entre la verificación hacia adelante y AC-3?**
  Respuesta: La verificación hacia adelante solo tacha valores en los vecinos de la variable recién asignada. AC-3 revisa todos los arcos y vuelve a revisar los que dependen de un dominio que se achicó, así que detecta también conflictos entre variables sin asignar.
- **En las franjas, el arco (E, C) con «C antes que E» tacha 09-10 y 10-11 de E. ¿Por qué?**
  Respuesta: Porque C solo puede ir a las 10-11 o a las 11-12, y ninguna de esas franjas es anterior a 09-10 ni a 10-11: esos valores de E no tienen pareja en C.
- **¿Por qué un CSP cuyo grafo es un árbol se resuelve sin retroceder?**
  Respuesta: Porque, después de hacer consistentes los arcos de cada padre hacia su hijo desde las hojas, al asignar de la raíz hacia las hojas siempre queda al menos un valor compatible con el del padre.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la consistencia de caminos (*path consistency*) y la *k*-consistencia, y por qué casi no se usan más allá de la consistencia de arcos?
   Pista: busca «path consistency k-consistency constraint networks».
2. ¿Cómo propaga un resolutor la restricción global «todas distintas» (*Alldiff*) mejor que con 810 restricciones binarias?
   Pista: busca «alldifferent constraint propagation Régin matching».
3. ¿Qué es la programación con restricciones sobre intervalos de tiempo (*cumulative*, *no overlap*) y cómo se usa para turnos de máquinas?
   Pista: busca «CP-SAT interval variables NoOverlap cumulative».
4. ¿Qué es el teorema de los cuatro colores y por qué su demostración de 1976 fue polémica?
   Pista: busca «teorema de los cuatro colores Appel Haken computadora».
5. ¿Cuál es el menor número de cifras que puede tener un sudoku con solución única y cómo se demostró?
   Pista: busca «minimum number of clues sudoku 17 McGuire».

## Para saber más

### Para saber más

- [Solving Every Sudoku Puzzle](https://norvig.com/sudoku.html) · el ensayo de Peter Norvig sobre propagación y búsqueda en el sudoku, en inglés
- [CP-SAT Solver](https://developers.google.com/optimization/cp/cp_solver) · la guía del resolutor de restricciones de Google OR-Tools, con ejemplos en Python, en inglés
- [MiniZinc](https://www.minizinc.org/) · el lenguaje de modelado de restricciones, con su tutorial y un entorno para probar modelos, en inglés
- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) · el libro de referencia de Russell y Norvig, con el capítulo de CSP y código, en inglés
