---
titulo: "Lógica de primer orden para representar conocimiento"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 09 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Lógica de primer orden para representar conocimiento

*Con lógica proposicional, Inés Calderón tenía que escribir una regla por cada calle de la ciudad. Con lógica de primer orden escribe una sola, que habla de todas las calles a la vez. Este capítulo elige el vocabulario de la ciudad de R-1, muestra cómo se unifican y se encadenan reglas con variables y termina en lo que la lógica no sabe decir: el tiempo, las excepciones y el sentido común.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html.

## Por qué no alcanza la lógica proposicional: objetos y relaciones

En el capítulo anterior, R-1 aprendió a deducir qué calles eran seguras con una base de conocimiento proposicional. Funcionaba, pero Inés Calderón, la ingeniera de Reparto Ejemplo que lo programa, terminó con un archivo enorme. La ciudad tiene 100 cruces y 180 calles, y cada símbolo proposicional nombra un hecho entero: `Cerrada_2_0_3_0` dice que la calle entre los cruces (2, 0) y (3, 0) está cerrada, y no tiene partes. Para decir «si una calle está cerrada, R-1 no puede pasar por ella» hacía falta escribir 180 reglas casi idénticas, una por calle, y otras 180 para el sentido contrario.

> **Imagínalo así.** Imagina un reglamento de tránsito escrito sin la palabra «vehículo». En lugar de «ningún vehículo puede estacionar en la esquina», diría «el auto de placa AB-123 no puede estacionar en la esquina», «el auto de placa AB-124 no puede…», y así con todos los autos del país. Cada auto nuevo obligaría a reescribir el reglamento. La lógica de primer orden agrega lo que falta: palabras para hablar de «cualquier auto» y de cómo se relacionan los autos con las esquinas.

La **lógica de primer orden** (*first-order logic*, también llamada lógica de predicados) supone que el mundo está hecho de **objetos** (los cruces, las calles, los paquetes, R-1) que tienen **relaciones** entre ellos. Su vocabulario tiene cuatro piezas:

- **Constantes** (*constants*), que nombran objetos: `r1`, `deposito`, `p3`.
- **Predicados** (*predicates*), que dicen si una relación vale entre objetos: `cerrada(X, Y)`, `entrega(a, c(3, 1))`. El número de argumentos es su **aridad** (*arity*): `cerrada/2` tiene dos.
- **Funciones** (*functions*), que construyen un objeto a partir de otros: `c(3, 1)` es el cruce de la columna 3 y la fila 1, y `hora(10, 30)` es una hora.
- **Variables** (*variables*) y **cuantificadores** (*quantifiers*): ∀ («para todo») y ∃ («existe»). En el estilo de Prolog que usa este capítulo, las variables empiezan con mayúscula y todo lo demás con minúscula.

Con eso, las 360 reglas de Inés se vuelven una:

$$
\forall x\, \forall y\; \big(\mathit{calle}(x, y) \land \lnot \mathit{cerrada}(x, y) \rightarrow \mathit{abierta}(x, y)\big)
$$

La sintaxis completa, la semántica con modelos y las demostraciones de corrección y completitud están en el curso [Lógica simbólica](https://aaramirez.github.io/logica-simbolica/temario.html). Aquí importa otra cosa: cómo se usa esta lógica para escribir lo que sabe un agente y cómo deduce con eso una máquina.

*Diagrama: **El mismo conocimiento en dos lógicas.** A la izquierda, la versión proposicional: un símbolo por hecho (`Cerrada_2_0_3_0`, `Cerrada_2_1_3_1`…) y una regla por calle, 360 en total para la ciudad de 10 × 10. A la derecha, la versión de primer orden: los mismos hechos como un predicado con argumentos y una sola regla con variables. La fila de abajo cuenta cuánto crece cada una cuando la ciudad pasa a 20 × 20.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html#09-diagrama-1))

La diferencia no es solo de tamaño. Una regla con variables vale para objetos que todavía no existen: si mañana Reparto Ejemplo agrega un barrio, la regla de las calles abiertas sigue sirviendo sin cambiar una letra. Y una base de primer orden se puede **preguntar** con variables: «¿qué cruces alcanza R-1?» no es una pregunta de sí o no, sino una pregunta cuya respuesta es una lista de objetos.

## Ingeniería del conocimiento: elegir el vocabulario de un dominio

Antes de escribir reglas hay que decidir de qué se va a hablar. A ese trabajo se le llama **ingeniería del conocimiento** (*knowledge engineering*): investigar un dominio, elegir qué objetos y relaciones importan y escribir con ellos lo que se sabe. Quien lo hace es un **ingeniero del conocimiento** (*knowledge engineer*), que casi nunca es el experto del dominio: Inés no sabe de reparto tanto como los despachadores de Reparto Ejemplo, pero sabe escribir lo que ellos saben.

*Diagrama: **El proceso de la ingeniería del conocimiento.** Siete pasos en un ciclo: identificar las preguntas que la base debe responder, reunir el conocimiento con los expertos, elegir el vocabulario (predicados, funciones y constantes), escribir el conocimiento general (las reglas), escribir el caso concreto (los hechos de hoy), preguntar y depurar. La flecha de vuelta, de «depurar» a «elegir el vocabulario», es la que más se recorre: casi todos los errores son de vocabulario, no de reglas.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html#09-diagrama-2))

Para la ciudad de R-1, Inés siguió esos pasos. Las preguntas que la base tenía que responder eran tres: qué cruces se pueden alcanzar, qué entregas son posibles hoy y cuáles son urgentes. De ahí salió este vocabulario, que usan el laboratorio y el código del curso:

| Predicado | Significa | Ejemplo |
|---|---|---|
| `calle(X, Y)` | hay una calle entre los cruces vecinos X e Y | `calle(c(0, 0), c(1, 0))` |
| `cerrada(X, Y)` | esa calle está cerrada hoy | `cerrada(c(2, 1), c(3, 1))` |
| `costo(X, Y, N)` | recorrerla toma N minutos | `costo(c(4, 4), c(5, 4), 3)` |
| `deposito(X)`, `recarga(X)` | dónde sale R-1 y dónde se recarga | `deposito(c(0, 0))` |
| `entrega(L, X)` | el punto de entrega L está en el cruce X | `entrega(a, c(3, 1))` |
| `paquete(P, L, H)` | el paquete P va a L antes de la hora H | `paquete(p1, a, 9)` |

Cada decisión de esa tabla tiene consecuencias. Inés escribió los cruces con una función, `c(3, 1)`, y no como constantes sueltas (`cruce31`), para que una regla pueda mirar las coordenadas: con `c(X, Y)` se puede escribir «el cruce de al lado» o «la distancia al depósito». Decidió que `calle` fuera **simétrica** escribiéndola en los dos sentidos, en lugar de agregar una regla `calle(Y, X) :- calle(X, Y)`. Y dejó la hora como un número entero, sin minutos, porque ninguna pregunta de hoy los necesita. Representar es elegir qué se deja fuera, la misma idea de abstraer del capítulo 2.

Dos errores aparecen siempre. El primero es mezclar niveles: escribir `rojo(semaforo3)` y `color(semaforo4, verde)` en la misma base, de modo que ninguna regla sirve para los dos. El segundo es confundir una **clase** (*class*) con un **individuo** (*individual*): «los paquetes urgentes van primero» habla de una categoría, y `p1` es un objeto de esa categoría. El capítulo siguiente trata esas categorías como ciudadanas de primera, con herencia.

## Unificación y encadenamiento en primer orden

Las reglas con variables obligan a resolver un problema nuevo. En lógica proposicional, para usar la regla `A ∧ B → C` bastaba con ver si `A` y `B` estaban en la base. Ahora la regla dice `abierta(X, Y) :- calle(X, Y), \+ cerrada(X, Y)`, y la base tiene `calle(c(0, 0), c(1, 0))`. Para usarla hay que darse cuenta de que, si X vale `c(0, 0)` e Y vale `c(1, 0)`, la condición de la regla y el hecho dicen lo mismo.

### La unificación

Una **sustitución** (*substitution*) es una lista de ligaduras de variables a términos, como `{X ↦ c(0, 0), Y ↦ c(1, 0)}`. **Unificar** (*unify*) dos expresiones es encontrar una sustitución que, aplicada a las dos, las vuelva idénticas. El algoritmo que la encuentra se llama **unificación** (*unification*) y lo publicó John Alan Robinson en 1965, como pieza central de su método de resolución.

> **Imagínalo así.** Unificar es como completar dos formularios que deben quedar iguales. Uno dice «Entrega de: R-1, paquete: ___, a las ___:30» y el otro, «Entrega de: ___, paquete: p7, a las 10:___». Se puede llenar cada blanco con lo que dice el otro formulario en el mismo lugar, y al final los dos dicen «R-1, p7, 10:30». Si en el mismo lugar uno dijera «R-1» y el otro «Veloz», no habría forma de igualarlos.

El algoritmo trabaja con una lista de pares pendientes, empezando por el par de las dos expresiones, y una sustitución vacía. Toma un par por vez y aplica la primera regla que corresponda:

1. Si los dos lados ya son iguales, se descarta el par.
2. Si un lado es una variable, se liga la variable al otro lado y se aplica esa ligadura a todo lo pendiente, salvo que la variable aparezca dentro del otro lado (abajo).
3. Si los dos son compuestos con el mismo nombre y la misma aridad, se reemplaza el par por los pares de sus argumentos, uno a uno.
4. En cualquier otro caso (dos constantes distintas, nombres distintos o aridades distintas), falla.

Si la lista se vacía, la sustitución acumulada es el **unificador más general** (*most general unifier*, MGU): el que liga lo justo y nada más. Unificar `entrega(r1, P, hora(H, 30))` con `entrega(X, p7, hora(10, M))` da `{X ↦ r1, P ↦ p7, H ↦ 10, M ↦ 30}`. Hay otros unificadores (uno que además ligue alguna variable de más), pero todos se obtienen del más general, y por eso es el que conviene usar.

La excepción del paso 2 se llama **verificación de ocurrencia** (*occurs check*). Unificar `X` con `sig(X)` no tiene solución finita: ligar X a `sig(X)` daría `sig(sig(sig(…)))`, un término infinito. El algoritmo debe revisar si la variable aparece dentro del otro término y fallar. Esa revisión cuesta tiempo, y por eso Prolog la omite por defecto: con ella, unificar se puede hacer en tiempo lineal en el tamaño de los términos (Paterson y Wegman, 1978) o casi lineal (Martelli y Montanari, 1982); sin ella, es más rápido en la práctica, pero se arriesga a aceptar ligaduras circulares.

*Diagrama: **El algoritmo de unificación.** De arriba abajo: se toma el primer par pendiente y se aplica la sustitución acumulada. Cuatro preguntas en orden: ¿son iguales? (se descarta), ¿alguno es variable? (verificación de ocurrencia y, si pasa, se liga), ¿mismo nombre y aridad? (se descompone en los pares de argumentos) y, si nada de eso, falla. La flecha de la izquierda vuelve al inicio mientras queden pares; al vaciarse la lista, la sustitución es el unificador más general.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html#09-diagrama-3))

> **Laboratorio interactivo: Unificador visual: dos expresiones y la sustitución que las hace iguales, o el punto donde fallan**
>
> Pulsa «Un paso» y sigue en los árboles el par que se compara (en naranja): las variables son óvalos rojos y las constantes, recuadros verdes. Prueba los seis ejemplos y después escribe los tuyos. Con «X contra f(X)», apaga la verificación de ocurrencia: ¿qué sustitución acepta el algoritmo y qué tiene de raro? En «La misma variable en los dos lados», ¿en qué paso se descubre la falla y por qué no antes?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html#09-lab-2

### Encadenar con variables

Con la unificación, el **modus ponens generalizado** (*generalized modus ponens*) es directo: si una regla dice `p1, p2, …, pn ⇒ q` y hay hechos que unifican con cada `pi` bajo una misma sustitución θ, se puede concluir `q` con θ aplicada. Las dos estrategias del capítulo anterior siguen valiendo, ahora con variables:

- El **encadenamiento hacia adelante** (*forward chaining*) parte de los hechos, dispara toda regla cuyas condiciones se cumplan, agrega lo deducido y repite hasta que una ronda entera no produzca nada nuevo. Ese punto se llama **punto fijo** (*fixed point*). Con la regla `alcanzable(Y) :- alcanzable(X), abierta(X, Y)`, la primera ronda agrega los vecinos del depósito; la segunda, los vecinos de esos, y así se expande una mancha por la ciudad, como un recorrido en anchura.
- El **encadenamiento hacia atrás** (*backward chaining*) parte de la pregunta. Para probar `alcanzable(c(3, 1))` busca una regla cuya cabeza unifique con la pregunta y trata de probar sus condiciones, que se vuelven preguntas nuevas. Es lo que hace Prolog: una búsqueda en profundidad sobre un árbol de submetas.

*Diagrama: **Encadenar hacia atrás: el árbol de submetas.** Arriba, la pregunta `puede_entregar(p1)`. Cada recuadro es una meta y debajo están las condiciones de la regla que la prueba, con la sustitución que salió de unificar escrita en la flecha. Las hojas verdes son hechos de la base. La rama rosa, `abierta(c(2, 1), c(3, 1))`, falla porque la calle está cerrada, y la búsqueda vuelve atrás para probar otro vecino. La ruta que queda prueba que el paquete p1 se puede entregar en A.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html#09-diagrama-4))

Una base hecha solo de hechos sin variables y reglas de este tipo, sin funciones que creen objetos nuevos, se llama **Datalog**. Su encadenamiento hacia adelante siempre termina, porque hay un número finito de hechos posibles, y se calcula en tiempo polinomial en la cantidad de hechos. Por eso Datalog vive hoy dentro de herramientas muy concretas: CodeQL, el analizador de código de GitHub, escribe sus consultas en un lenguaje derivado de Datalog; el motor Soufflé corre análisis de programas Java como Doop; y la consulta recursiva `WITH RECURSIVE` de SQL calcula, en el fondo, el mismo punto fijo.

> **Laboratorio interactivo: Escribe reglas sobre la ciudad del robot (calles, horarios, paquetes) y pregunta qué se puede deducir**
>
> Empieza con la base 2: el mapa marca en azul los cruces que R-1 alcanza desde el depósito. Toca las calles que rodean la entrega E (7, 7) hasta cerrarla por completo y mira cómo cambia la mancha y el número de rondas. Pasa a la base 3 y pregunta por las entregas aisladas. En la base 4, cambia la hora límite de un paquete y mira quién deja de ser urgente. La base 5 tiene un error: lee el mensaje y corrige la regla.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html#09-lab-1

### Práctica (en la terminal): Unificar y encadenar con el código del curso

Vas a usar el módulo `logica` del proyecto `iacl-ejemplo` para unificar expresiones y para deducir, hacia adelante y hacia atrás, qué paquetes puede entregar R-1. Necesitas Python 3.11 o más nuevo, sin bibliotecas extra. Descarga y descomprime el proyecto (los dos primeros comandos), entra a su carpeta y crea un entorno virtual:

```
# Windows
curl.exe -L -o iacl-ejemplo.zip https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip
tar -xf iacl-ejemplo.zip
cd iacl-ejemplo
python -m venv .venv
.venv\Scripts\activate

# macOS y Linux
curl -L -o iacl-ejemplo.zip https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip
unzip iacl-ejemplo.zip
cd iacl-ejemplo
python3 -m venv .venv
source .venv/bin/activate
```

1. Corre la solución de este capítulo y lee sus tres partes: las unificaciones paso a paso, el encadenamiento hacia adelante ronda por ronda y las preguntas hacia atrás.

```
python -m cap09
```

2. Abre `logica/ciudad.kb`, la base que usa: los puntos con nombre del mapa (el depósito, las entregas, la recarga) unidos por tramos, cuatro paquetes y siete reglas. Ojo con la notación, que no es la de Prolog: las variables empiezan con `?` (`?x`), las constantes con mayúscula (`Deposito`) y las reglas se escriben `condición & condición => conclusión`.
3. Haz tu propia pregunta hacia atrás: a qué lugares llega R-1 saliendo de D.

```
python -m cap09 --pregunta "Llega(D, ?z)"
```

**Qué observar:** la unificación de `Llega(?x, F(?x))` con `Llega(?y, ?y)` falla por la verificación de ocurrencia, como «X contra f(X)» en el laboratorio, y la de `Tramo(?x, ?x)` con `Tramo(A, B)` falla tarde, al encontrar dos constantes distintas. El encadenamiento hacia adelante parte de 29 hechos y 7 reglas, agrega 28, 18, 25, 24, 10 y 1 hechos en seis rondas, y se detiene en el punto fijo con 135 hechos. P4 no es entregable: su destino, `Bodega`, no está en el mapa, y ninguna regla puede probar que R-1 llegue allí. La recursión de `Llega` es la misma de `alcanzable` en el laboratorio.

## Resolución y Prolog en una línea (completos en Lógica simbólica)

El encadenamiento funciona con reglas de la forma «si esto y esto, entonces aquello», las **cláusulas de Horn** (*Horn clauses*). Para la lógica de primer orden completa, con disyunciones en la conclusión y negaciones en cualquier lugar, el método general es la **resolución** (*resolution*) de Robinson: se pasa todo a cláusulas, se niega lo que se quiere probar y se combinan cláusulas, unificando, hasta encontrar una contradicción. Prolog, creado por Alain Colmerauer y Philippe Roussel en Marsella en 1972, es la resolución restringida a cláusulas de Horn y buscada en profundidad, de izquierda a derecha. Las dos cosas se desarrollan en [Lógica simbólica](https://aaramirez.github.io/logica-simbolica/temario.html), con sus formas normales, su completitud y la programación en Prolog. Aquí basta con probar las reglas de la ciudad en un Prolog de verdad.

### Práctica (en el navegador): Las reglas de la ciudad en SWISH, el Prolog del navegador

Vas a escribir una parte de la base de R-1 en SWI-Prolog, que se puede usar desde el navegador sin instalar nada ni registrarse, y a comparar su encadenamiento hacia atrás con el del laboratorio.

1. Abre https://swish.swi-prolog.org/ y elige «Program» para crear un programa nuevo.
2. Pega este programa en el panel de la izquierda (una esquina de la ciudad, con las tres calles cerradas junto a la entrega A):

```
calle(c(X1,Y), c(X2,Y)) :- between(0, 3, Y), between(0, 3, X1), X2 is X1 + 1, X2 =< 3.
calle(c(X,Y1), c(X,Y2)) :- between(0, 3, X), between(0, 3, Y1), Y2 is Y1 + 1, Y2 =< 3.
vecino(A, B) :- calle(A, B).
vecino(A, B) :- calle(B, A).
cerrada(c(2,0), c(3,0)).
cerrada(c(2,1), c(3,1)).
cerrada(c(2,2), c(3,2)).
cerrada_ab(A, B) :- cerrada(A, B).
cerrada_ab(A, B) :- cerrada(B, A).
abierta(A, B) :- vecino(A, B), \+ cerrada_ab(A, B).
ruta(A, A, _, [A]).
ruta(A, B, Vistos, [A|Resto]) :- abierta(A, C), \+ member(C, Vistos), ruta(C, B, [C|Vistos], Resto).
```

3. En el panel de abajo a la derecha escribe `ruta(c(0,0), c(3,1), [c(0,0)], R).` y pulsa «Run!». Pide más respuestas con «Next».
4. Prueba también `abierta(c(2,1), X).` y `unify_with_occurs_check(X, f(X)).` frente a `X = f(X).`

**Qué observar:** Prolog encuentra primero una ruta larga y extraña, no la más corta: busca en profundidad y prueba los vecinos en el orden en que están escritas las reglas. Cada «Next» vuelve atrás y prueba otra rama del árbol de submetas. La lista `Vistos` evita que entre en un ciclo, el mismo problema de la búsqueda en profundidad del capítulo 3. Y `X = f(X)` no falla: SWI-Prolog crea un término cíclico porque, como todo Prolog, no hace la verificación de ocurrencia salvo que se le pida.

## Eventos, tiempo y cambio: el problema del marco

Hasta aquí, la base describe una fotografía: las calles cerradas de hoy, los paquetes de hoy. Pero R-1 se mueve, entrega paquetes y gasta batería, y una base útil tiene que decir qué cambia con cada acción. La primera respuesta formal fue el **cálculo de situaciones** (*situation calculus*) de John McCarthy y Patrick Hayes, en su artículo de 1969 «Some Philosophical Problems from the Standpoint of Artificial Intelligence». La idea es agregar a cada hecho que cambia un argumento más, la **situación** (*situation*) en que vale:

- `en(r1, c(0, 0), s0)`: en la situación inicial, R-1 está en el depósito.
- `resultado(mover(c(0, 0), c(1, 0)), s0)` es la situación que resulta de moverse.
- Los hechos que cambian con el tiempo se llaman **fluentes** (*fluents*): la posición de R-1, la carga de la batería, qué paquetes lleva.

Con eso se escribe el **efecto** de una acción: después de moverse de A a B, R-1 está en B. Y aquí aparece el problema. ¿Sigue cerrada la calle (2, 1)–(3, 1) después de que R-1 se mueve? ¿Sigue el paquete p3 en el depósito? Para la lógica, nada lo garantiza: la regla de efecto dice qué cambió, no qué siguió igual. Habría que escribir, para cada acción y cada fluente, un **axioma de marco** (*frame axiom*) que diga «moverse no cambia las calles cerradas», «moverse no cambia los paquetes del depósito»… Con A acciones y F fluentes, son del orden de A × F axiomas. McCarthy y Hayes le pusieron nombre: el **problema del marco** (*frame problem*).

*Diagrama: **El problema del marco.** A la izquierda, la situación s0 con cuatro fluentes: dónde está R-1, la batería, la calle cerrada y el paquete p3 en el depósito. La acción `mover` lleva a la situación s1. Solo un fluente cambia (la posición, en azul); los otros tres siguen iguales (gris), pero la lógica no lo sabe si nadie lo escribe. Abajo, las dos salidas: un axioma de marco por cada par acción-fluente o un axioma de estado sucesor por fluente, que dice «cambia solo si alguna acción lo cambió».* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html#09-diagrama-5))

> **Imagínalo así.** Es como dejar instrucciones a alguien que cuida tu casa y lo toma todo al pie de la letra. Le dices «riega las plantas» y vuelves para encontrar la cocina inundada, porque nadie le dijo que regar no incluía dejar la llave abierta. Las personas suponemos que todo lo que no se mencionó queda como estaba; una lógica clásica no supone nada.

Hubo dos salidas prácticas. Raymond Reiter propuso en 1991 los **axiomas de estado sucesor** (*successor-state axioms*): uno por fluente, que dice «este fluente vale después de la acción si la acción lo hizo verdadero, o si ya valía y la acción no lo hizo falso». Así hacen falta del orden de F axiomas, no A × F. La otra salida fue el **cálculo de eventos** (*event calculus*) de Robert Kowalski y Marek Sergot (1986), que razona con eventos que ocurren en instantes y con fluentes que se inician y se terminan, y supone que un fluente persiste mientras ningún evento lo termine. Esa suposición de inercia es la misma que STRIPS convierte en ingeniería en el capítulo 13: una acción se describe solo por lo que agrega y lo que borra, y todo lo demás se copia igual.

Junto al problema del marco hay dos parientes. El **problema de la calificación** (*qualification problem*): para que «moverse lleva a R-1 al cruce vecino» sea cierto, habría que enumerar todas las condiciones que lo impiden (batería agotada, rueda trabada, un camión estacionado encima de la acera), y la lista no termina. El **problema de la ramificación** (*ramification problem*): los efectos indirectos, como que al moverse R-1 también se mueven los paquetes que lleva.

## Expresividad frente a tratabilidad: el precio de decir más

La lógica de primer orden puede decir casi cualquier cosa, y eso se paga. Alonzo Church y Alan Turing demostraron en 1936 que no existe un algoritmo que decida siempre si una fórmula de primer orden es consecuencia de otras. La consecuencia lógica es **semidecidible** (*semidecidable*): si la fórmula se sigue, la resolución termina encontrando la prueba; si no se sigue, puede buscar para siempre sin poder anunciarlo. Hector Levesque y Ronald Brachman resumieron el dilema en 1985: cuanto más expresivo es un lenguaje de representación, más difícil es razonar con él, y un diseñador sensato elige el lenguaje menos expresivo que alcance para su problema.

*Diagrama: **La escalera de la expresividad.** De abajo arriba, lenguajes cada vez más expresivos, con lo que cuesta responder una pregunta en cada uno: cláusulas de Horn proposicionales (tiempo lineal), Datalog (polinomial en el número de hechos), lógica proposicional completa (SAT, NP-completo), lógicas de descripción como OWL 2 DL (decidibles, pero con casos muy costosos) y lógica de primer orden completa (semidecidible). A la derecha, dónde vive cada uno hoy: reglas de negocio, CodeQL, verificadores de circuitos, ontologías médicas y demostradores de teoremas.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html#09-diagrama-6))

La escalera explica decisiones que parecen arbitrarias. Prolog se limita a cláusulas de Horn para que su búsqueda sea simple. Datalog prohíbe las funciones que crean objetos nuevos para garantizar que todo cálculo termine. Las **lógicas de descripción** (*description logics*), que el capítulo siguiente presenta como la base de las ontologías, se escriben sin variables y sin funciones para seguir siendo **decidibles** (*decidable*): siempre hay una respuesta, aunque a veces tarde. El estándar OWL 2 del W3C llega más lejos y define tres **perfiles** (*profiles*), EL, QL y RL, recortados a propósito para responder en tiempo polinomial con bases enormes. SNOMED CT, la terminología médica con más de 300.000 conceptos, cabe en el perfil EL justamente por eso.

La moraleja para Inés fue práctica: la base de R-1 es Datalog con negación estratificada, la que usa el laboratorio. No puede decir «hay alguna calle cerrada en la fila 4, pero no sé cuál», que pide una disyunción. A cambio, cada pregunta se responde en milisegundos y siempre termina.

## Los límites de la lógica: excepciones, sentido común y razonamiento no monótono

La lógica clásica tiene una propiedad que en matemática es una virtud y en el mundo, un problema: es **monótona** (*monotonic*). Si una conclusión se sigue de una base, se sigue también de cualquier base más grande. Agregar hechos nunca obliga a retirar una conclusión. Pero el razonamiento cotidiano no funciona así. «Las calles de la ciudad están abiertas» es una buena regla hasta que llega el aviso de una obra, y entonces hay que retirar la conclusión «la calle (5, 7)–(5, 8) está abierta», no sumar una contradicción.

La base del laboratorio ya hace trampa en ese sentido. La regla `abierta(X, Y) :- calle(X, Y), \+ cerrada(X, Y)` no dice «la calle no está cerrada», sino «no puedo deducir que esté cerrada». Esa lectura del `\+` se llama **negación como falla** (*negation as failure*), y descansa en la **suposición de mundo cerrado** (*closed-world assumption*) que formuló Raymond Reiter en 1978: lo que no está en la base, o no se deduce de ella, se toma por falso. Una base de datos la usa siempre: si un vuelo no aparece en la tabla, no existe. Con ella, agregar `cerrada(c(5,7), c(5,8))` retira la conclusión `abierta(c(5,7), c(5,8))`. El razonamiento dejó de ser monótono.

Las lógicas que formalizan esto se llaman **no monótonas** (*nonmonotonic*). Las dos clásicas son de 1980: la **lógica por defecto** (*default logic*) de Reiter, con reglas del tipo «si algo es un ave y no hay razón para pensar que no vuela, entonces vuela», y la **circunscripción** (*circumscription*) de McCarthy, que minimiza lo anormal: supone que solo son excepciones las cosas que se sabe que lo son. Las dos responden la pregunta de las excepciones, pero razonar con ellas es todavía más costoso que con lógica clásica, y nunca se volvieron una herramienta de uso diario. Lo que sí quedó fue la versión práctica: la negación como falla de Prolog y Datalog, y la **programación de conjuntos de respuestas** (*answer set programming*), que usan hoy resolutores como clingo.

Detrás de las excepciones está un problema más grande: el **conocimiento de sentido común** (*commonsense knowledge*). Que un paquete mojado puede romperse, que una persona no puede recibir una entrega si no está en casa, que una calle en obra suele seguir en obra mañana. Douglas Lenat empezó en 1984 el proyecto Cyc para escribir ese conocimiento a mano en lógica, y en cuatro décadas reunió millones de afirmaciones sin llegar a cubrir lo que sabe un niño. La lección que dejó es la que motiva los capítulos que siguen: hay conocimiento que no cabe en reglas ciertas. Las excepciones con herencia y valores por defecto son el tema del capítulo 10, y el «suele» y el «probablemente», el del capítulo 11.

> **Un caso real.** Un operador de mapas para reparto, como los que usan las empresas de logística, guarda en su base las restricciones de cada calle: sentido, cierres programados, horarios de carga y descarga, peso máximo. Muchas se escriben como reglas con variables, no como una lista calle por calle: «ningún vehículo de más de 3,5 toneladas entra al casco histórico entre las 7 y las 10», «las calles de una feria se cierran los sábados». Un motor de reglas las evalúa antes de que el planificador de rutas calcule nada, con negación como falla: una calle sin restricción registrada se considera abierta. Cuando llega un cierre no previsto, se agrega un hecho y las conclusiones que dependían de esa calle se retiran solas.

> **En la práctica.** **La base de la ciudad, en una pantalla.** Inés reemplazó las 360 reglas proposicionales de R-1 por seis predicados y cuatro reglas. Probó la base con la pregunta que más le importaba a Reparto Ejemplo, «¿qué entregas son posibles hoy?», y descubrió que A, a cuatro cuadras del depósito, solo se alcanza por un rodeo de ocho: las tres calles de obra entre las columnas 2 y 3 la separan. Cuando el jefe de operaciones le preguntó si la base podía decir «la obra termina el jueves», Inés le mostró el problema del marco: para eso hacía falta tiempo, y el tiempo, bien hecho, era trabajo del planificador. Y cuando le preguntó por qué un furgón no podía usar las aceras que R-1 sí usa, abrió el capítulo de las categorías.

## La idea clave

La lógica de primer orden habla de objetos y relaciones, con variables y cuantificadores, y por eso una sola regla vale para todas las calles de la ciudad, incluso las que todavía no existen. Escribir una base es sobre todo elegir el vocabulario: qué objetos, qué predicados y qué se deja fuera. Para razonar con variables hace falta la unificación, que encuentra la sustitución más general que iguala dos expresiones, con la verificación de ocurrencia para no aceptar términos infinitos; con ella, el encadenamiento hacia adelante llega a un punto fijo y el hacia atrás construye un árbol de submetas. Decir más cuesta: la lógica de primer orden completa es semidecidible, y por eso Datalog, Prolog y OWL eligen subconjuntos que siempre responden. El tiempo trae el problema del marco, y las excepciones obligan a abandonar la monotonía con la negación como falla. Elegir bien los objetos y las relaciones del dominio es la mitad del trabajo de representar conocimiento.

## Pruébate

### Pruébate

- **¿Por qué la base proposicional de R-1 necesitaba 360 reglas y la de primer orden, una?**
  Respuesta: Porque en lógica proposicional cada símbolo es un hecho entero sin partes (`Cerrada_2_0_3_0`), así que hace falta una regla por calle y por sentido. En primer orden, `cerrada(X, Y)` tiene argumentos, y una regla con variables vale para todas las calles.
- **¿Cuál es el unificador más general de `ruta(deposito, Y, Y)` y `ruta(X, puntoB, X)`?**
  Respuesta: No existe: X se liga a `deposito`, Y a `puntoB`, y el tercer par queda `puntoB = deposito`, dos constantes distintas. Falla.
- **¿Qué es la verificación de ocurrencia y por qué Prolog la omite?**
  Respuesta: Es comprobar, antes de ligar una variable X a un término t, que X no aparezca dentro de t (si aparece, la ligadura daría un término infinito). Prolog la omite por defecto porque cuesta tiempo en cada unificación.
- **¿Qué es el punto fijo del encadenamiento hacia adelante?**
  Respuesta: El momento en que una ronda completa de disparar reglas no agrega ningún hecho nuevo; ahí el encadenamiento se detiene, porque ya se dedujo todo lo que se podía.
- **¿Qué dice el problema del marco?**
  Respuesta: Que, al describir una acción con lógica, no basta con escribir lo que cambia: también habría que escribir todo lo que no cambia (los axiomas de marco), del orden de acciones por fluentes.
- **¿Por qué la regla `abierta(X, Y) :- calle(X, Y), \+ cerrada(X, Y)` hace que el razonamiento sea no monótono?**
  Respuesta: Porque `\+` es negación como falla: con la base actual concluye que una calle está abierta, pero al agregar el hecho de que está cerrada, esa conclusión se retira. En lógica monótona, agregar hechos nunca retira conclusiones.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la skolemización y por qué hace falta para pasar una fórmula con ∃ a la forma clausal de la resolución?
   Pista: busca «Skolem functions clausal form resolution».
2. ¿Qué es la indexación de términos (*term indexing*) y cómo encuentran los motores de reglas, entre millones de hechos, los que pueden unificar con una condición?
   Pista: busca «first-argument indexing Prolog» y «discrimination trees».
3. ¿En qué se diferencia la evaluación seminaive de Datalog de la evaluación ingenua, y cuánto trabajo ahorra?
   Pista: busca «semi-naive evaluation Datalog».
4. ¿Qué es la lógica de segundo orden y qué puede decir que la de primer orden no puede?
   Pista: busca «second-order logic transitive closure expressiveness».
5. ¿Qué es el modelo estable (*stable model*) de un programa con negación, y por qué `p :- \+ q. q :- \+ p.` tiene dos?
   Pista: busca «stable model semantics Gelfond Lifschitz 1988».

## Para saber más

### Para saber más

- [Some Philosophical Problems from the Standpoint of Artificial Intelligence](https://www-formal.stanford.edu/jmc/mcchay69.pdf) · el artículo de McCarthy y Hayes (1969) donde nacen el cálculo de situaciones y el problema del marco, en inglés
- [The Frame Problem](https://plato.stanford.edu/entries/frame-problem/) · la entrada de la Stanford Encyclopedia of Philosophy, en inglés
- [Non-monotonic Logic](https://plato.stanford.edu/entries/logic-nonmonotonic/) · lógica por defecto, circunscripción y sus parientes, en inglés
- [SWISH](https://swish.swi-prolog.org/) · SWI-Prolog en el navegador, sin instalar nada
- [OWL 2 Web Ontology Language Profiles](https://www.w3.org/TR/owl2-profiles/) · los perfiles EL, QL y RL y por qué son tratables, en inglés
