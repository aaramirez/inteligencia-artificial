---
titulo: "Razonar con incertidumbre: redes bayesianas"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 11 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Razonar con incertidumbre: redes bayesianas

*R-1 llegó tarde a la entrega C. ¿Se averió, o solo llovió y había tráfico? Las reglas del capítulo anterior no saben contestar «probablemente», y los factores de certeza se equivocan cuando las causas están relacionadas. Este capítulo arma la red bayesiana del retraso con los números del código del curso, la recorre de la causa al efecto y del efecto a la causa, y muestra cómo una evidencia nueva puede bajar la sospecha sobre otra causa.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html.

## Por qué la lógica sola no alcanza: sensores ruidosos y conocimiento incompleto

Un martes, R-1 llegó 25 minutos tarde a la entrega C. El jefe de operaciones de Reparto Ejemplo quiso saber si había que mandarlo al taller. Inés Calderón abrió la base de reglas del capítulo anterior y encontró reglas como «si llueve, hay tráfico» y «si hay tráfico, R-1 llega tarde». Ninguna era cierta del todo. Hay días de lluvia sin tráfico y días de tráfico en que R-1 llega a tiempo. Y al revés: que llegara tarde no probaba nada, porque un retraso lo explica la lluvia, el tráfico o una avería, y a veces ninguna de las tres.

> **Imagínalo así.** Un médico no razona con certezas. Si un paciente tiene fiebre, piensa en una gripe, en una infección o en algo más raro, y le da a cada causa un peso según lo común que es y lo bien que explica la fiebre. Si después ve un análisis que confirma la gripe, la sospecha de lo raro baja, aunque el análisis no diga nada sobre lo raro. No cambió la fiebre: cambió lo que la explica.

La lógica falla aquí por tres razones, que Stuart Russell y Peter Norvig resumen en su libro de referencia:

- **Pereza** (*laziness*): escribir todas las excepciones de una regla es imposible. «Si llueve hay tráfico, salvo que sea domingo, o feriado, o que llueva poco, o…». Es el problema de la calificación del capítulo 9.
- **Ignorancia teórica** (*theoretical ignorance*): nadie conoce todas las causas de un retraso.
- **Ignorancia práctica** (*practical ignorance*): aunque se conocieran, R-1 no puede observarlas todas. Su sensor de tráfico falla, y el estado de sus motores lo conoce solo a medias.

La salida es dejar de preguntar «¿es verdad?» y preguntar «¿cuánto lo creo?». La **probabilidad** (*probability*) mide ese **grado de creencia** (*degree of belief*) con un número entre 0 y 1. No dice que el mundo sea aleatorio: dice cuánta información le falta al agente. Para Inés, «la probabilidad de avería es 5 %» quiere decir que, de cada cien entregas parecidas, en unas cinco R-1 tiene un problema mecánico. Con números así, el agente puede combinar evidencias de manera coherente, algo que los factores de certeza del capítulo 10 no garantizaban.

## Probabilidad y regla de Bayes en una línea (completas en Probabilidad, de Matemática)

Bastan tres ideas, que el curso [Probabilidad](https://aaramirez.github.io/mate-probabilidad/temario.html) desarrolla con cuidado:

- La **probabilidad condicional** (*conditional probability*) $P(A \mid B)$ es la probabilidad de A cuando se sabe que B ocurrió: $P(A \mid B) = P(A \land B) / P(B)$.
- La **regla del producto** (*product rule*): $P(A \land B) = P(A \mid B)\, P(B)$.
- La **regla de Bayes** (*Bayes' rule*), que sale de escribir el producto de las dos maneras:

$$
P(\text{causa} \mid \text{efecto}) = \frac{P(\text{efecto} \mid \text{causa})\; P(\text{causa})}{P(\text{efecto})}
$$

Su valor está en la dirección. El conocimiento suele venir **de la causa al efecto**: el taller sabe que, si R-1 tiene una avería, llega tarde el 91,5 % de las veces. Pero lo que se observa es el efecto, y lo que se quiere saber es la causa. La regla de Bayes da vuelta la flecha. Con los números del código del curso, la avería ocurre el 5 % de las veces y R-1 llega tarde en el 25 % de las entregas, así que

$$
P(\text{Avería} \mid \text{Retraso}) = \frac{0{,}915 \times 0{,}05}{0{,}25} = 0{,}183
$$

Ver el retraso multiplica la sospecha de avería casi por cuatro, de 5 % a 18,3 %, pero todavía es más probable que R-1 esté bien. A $P(\text{causa})$ se la llama **probabilidad previa** (*prior probability*) y al resultado, **probabilidad posterior** (*posterior probability*).

## Independencia condicional: la idea que hace manejable el problema

La forma más directa de razonar con incertidumbre es escribir la **distribución conjunta** (*joint distribution*): la probabilidad de cada combinación posible de valores. Con las cuatro variables del retraso (Lluvia, Tráfico, Avería y Retraso, cada una verdadera o falsa) son 2⁴ = 16 combinaciones, y con la tabla se responde cualquier pregunta sumando filas. El problema es el tamaño: con 30 variables, 2³⁰, más de mil millones de filas. Nadie puede estimar tantos números, ni guardarlos, ni sumarlos.

Lo que salva la situación es que la mayoría de las variables no tienen que ver directamente con la mayoría de las otras. Dos variables son **independientes** (*independent*) si saber una no cambia la probabilidad de la otra: la lluvia no hace que R-1 se averíe más, así que $P(\text{Avería} \mid \text{Lluvia}) = P(\text{Avería})$. Y hay una forma más útil y más común, la **independencia condicional** (*conditional independence*): dos variables que dependen entre sí dejan de depender cuando se conoce una tercera. La lluvia y el retraso están relacionados, pero solo a través del tráfico: si Inés ya sabe que hubo tráfico, saber además que llovió no le dice nada nuevo sobre el retraso. Se escribe

$$
P(\text{Retraso} \mid \text{Tráfico}, \text{Lluvia}) = P(\text{Retraso} \mid \text{Tráfico})
$$

*Diagrama: **Cuántos números hay que conocer.** A la izquierda, la tabla conjunta: con n variables de dos valores, 2ⁿ − 1 números independientes (15 para las cuatro del retraso, más de mil millones para 30). A la derecha, una red bayesiana en la que cada variable tiene a lo sumo k padres: como mucho n · 2ᵏ números (8 para la red del retraso; 240 para 30 variables con hasta tres padres). Las barras usan escala logarítmica.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html#11-diagrama-1))

Cada independencia que se reconoce le quita filas a la tabla. Con suficientes, la tabla de mil millones de filas se reemplaza por unas pocas tablas pequeñas. Esa es exactamente la idea de una red bayesiana.

## Redes bayesianas: el grafo, las tablas y lo que significa cada flecha

Una **red bayesiana** (*Bayesian network*) tiene dos partes:

1. Un **grafo dirigido acíclico** (*directed acyclic graph*, DAG): un nodo por variable y una flecha de A a B cuando A influye directamente en B. «Acíclico» quiere decir que siguiendo las flechas nunca se vuelve al punto de partida.
2. Una **tabla de probabilidad condicional** (*conditional probability table*, CPT) por nodo: la probabilidad de cada valor del nodo para cada combinación de valores de sus padres.

El nombre lo puso Judea Pearl en 1985, en un artículo sobre memoria y razonamiento con evidencias, y su libro de 1988, *Probabilistic Reasoning in Intelligent Systems*, convirtió las redes en la herramienta estándar de la IA para la incertidumbre. Pearl recibió el premio Turing de 2011 por ese trabajo y por el que hizo después sobre causalidad.

La red del retraso es la que trae el código del curso, en `bayes/red.py`:

*Diagrama: **La red bayesiana del retraso de R-1.** Cuatro nodos: Lluvia apunta a Tráfico, y Tráfico y Avería apuntan a Retraso. Junto a cada nodo, su tabla: P(Lluvia) = 0,20; P(Tráfico) es 0,70 si llueve y 0,20 si no; P(Avería) = 0,05; P(Retraso) depende de las cuatro combinaciones de tráfico y avería, de 0,05 (ni tráfico ni avería) a 0,95 (las dos). Abajo, la fórmula que une todo: la probabilidad conjunta es el producto de las cuatro tablas.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html#11-diagrama-2))

Lo que significa la red está en una sola fórmula. La probabilidad de cualquier combinación completa de valores es el producto de lo que dice cada tabla:

$$
P(L, T, A, R) = P(L)\; P(T \mid L)\; P(A)\; P(R \mid T, A)
$$

Por ejemplo, la probabilidad de que llueva, haya tráfico, R-1 esté sano y llegue tarde es 0,20 × 0,70 × 0,95 × 0,60 = 0,0798. La red tiene ocho números en sus tablas en lugar de los 15 de la tabla conjunta. La diferencia parece chica con cuatro variables, pero es la que separa lo imposible de lo trivial con treinta.

Una flecha dice «influye directamente», y la **ausencia** de una flecha dice algo todavía más importante: una independencia. No hay flecha de Lluvia a Avería (son independientes), ni de Lluvia a Retraso (la lluvia actúa solo a través del tráfico). En general, cada nodo es condicionalmente independiente de los que no son sus descendientes, dados sus padres. Con esa regla se leen tres patrones que aparecen en cualquier red:

*Diagrama: **Tres formas de conectar tres nodos.** A la izquierda, una cadena (Lluvia → Tráfico → Retraso): observar el nodo del medio corta el paso de información. En el centro, una causa común (Tráfico ← Lluvia → Piso mojado): observar la causa vuelve independientes a sus efectos. A la derecha, un efecto común o colisionador (Tráfico → Retraso ← Avería): las dos causas son independientes, pero observar el efecto las vuelve dependientes. Abajo, en una línea, qué pasa con cada patrón si se observa el nodo del medio.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html#11-diagrama-3))

El tercer patrón es el sorprendente, y la sección «Explicar descartando» lo muestra con números. La regla general para decidir, en una red de cualquier tamaño, si dos variables quedan independientes dada cierta evidencia se llama **separación d** (*d-separation*), y se arma con estos tres patrones.

¿De dónde salen los números? En los años 80 los daban los expertos, y la estructura de la red les facilitaba el trabajo: es más fácil estimar «cuánto tráfico hay cuando llueve» que la probabilidad de una combinación de cuatro cosas. Hoy suelen **aprenderse de datos**: si Reparto Ejemplo registra cada entrega con el clima, el tráfico y el estado de R-1, contar frecuencias llena las tablas. Aprender también la estructura, qué flechas poner, es un problema más difícil que se trata en [Estadística bayesiana](https://aaramirez.github.io/mate-estadistica-bayesiana/temario.html).

## Inferencia: de la causa al efecto y del efecto a la causa

Con la red armada, la **inferencia** (*inference*) es calcular la probabilidad de las variables que interesan dadas las que se observaron, la **evidencia** (*evidence*). Hay dos direcciones naturales:

- **Inferencia causal o predictiva** (*causal inference*), siguiendo las flechas: si llueve, ¿qué tan probable es que R-1 llegue tarde? La probabilidad del retraso sube de 25 % a 46 %.
- **Inferencia diagnóstica** (*diagnostic inference*), contra las flechas: si R-1 llegó tarde, ¿qué tan probable es cada causa? La avería pasa de 5 % a 18,3 %, la lluvia de 20 % a 36,8 % y el tráfico de 30 % a 74,1 %.

El método más simple es la **inferencia por enumeración** (*inference by enumeration*), la que usa el código del curso: para calcular $P(\text{Avería} \mid \text{Retraso})$, se suman las filas de la conjunta en las que R-1 llegó tarde y está averiado, se suman todas las filas en las que llegó tarde, y se divide. Cada fila se calcula con el producto de las tablas, así que la conjunta nunca se guarda: se genera fila por fila.

*Diagrama: **Inferencia por enumeración, paso a paso.** Arriba, la pregunta: P(Avería | Retraso = sí). En el centro, las ocho combinaciones de Lluvia, Tráfico y Avería con Retraso = sí, cada una con su producto de tablas; las cuatro con avería, en rosa, suman 0,04575, y las ocho suman 0,25. Abajo, la división: 0,04575 / 0,25 = 0,183. Las variables que no se observaron ni se preguntaron (Lluvia y Tráfico) se suman, porque pueden haber valido cualquier cosa.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html#11-diagrama-4))

> **Laboratorio interactivo: Red bayesiana del retraso de una entrega (lluvia, tráfico, avería): fija evidencias y mira cómo se actualizan todas las probabilidades**
>
> Toca el nodo Retraso para marcarlo como observado (sí) y mira qué barras suben: las tres causas a la vez. Después marca Lluvia = sí sin observar el retraso: ¿se mueve la avería? Abre la tabla de la enumeración para ver qué filas quedan con cada evidencia. Por último, con el retraso observado, mueve P(Avería): ¿desde qué valor la avería pasa del 50 %, es decir, se vuelve más probable que R-1 esté averiado que sano?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html#11-lab-1

La enumeración tiene un problema: su costo crece exponencialmente con el número de variables ocultas, porque recorre todas sus combinaciones. Hay dos maneras de mejorarla:

- La **eliminación de variables** (*variable elimination*) evita repetir cuentas: suma una variable oculta por vez y guarda los resultados intermedios en tablas pequeñas, como la programación dinámica. En redes con forma de árbol, la inferencia exacta se hace en tiempo lineal con el algoritmo de **propagación de creencias** (*belief propagation*) de Pearl.
- La **inferencia aproximada** (*approximate inference*) renuncia a la exactitud. La más simple es el **muestreo por rechazo** (*rejection sampling*): se generan miles de situaciones al azar siguiendo las tablas de la red, se descartan las que contradicen la evidencia y se cuenta en cuántas de las que quedan R-1 estaba averiado.

En redes generales no hay atajo: Gregory Cooper demostró en 1990 que la inferencia exacta en redes bayesianas es NP-difícil. Las bibliotecas reales combinan los dos caminos según la forma de la red. En Python, pgmpy implementa enumeración, eliminación de variables y muestreo; los lenguajes de **programación probabilística** (*probabilistic programming*) como PyMC o Stan, que se usan en estadística bayesiana, generalizan la idea a variables continuas.

### Práctica (en la terminal): Enumeración y muestreo con la red del curso

Vas a correr la red bayesiana del proyecto `iacl-ejemplo` (`bayes/red.py`), preguntarle por cada causa del retraso con distintas evidencias y comparar la inferencia exacta con el muestreo por rechazo. Usa la carpeta del proyecto con el entorno activado, como en la práctica del capítulo 9 (si no la tienes, los comandos de descarga están allí).

1. Corre la solución del capítulo:

```
python -m cap11
```

2. Lee la primera tabla: la probabilidad de cada variable sin evidencia y con seis evidencias distintas, calculadas por enumeración exacta. Debajo, la frase de explicar descartando.
3. Lee la segunda tabla: la estimación de P(Avería | Retraso = sí) por muestreo por rechazo con 100, 1.000, 10.000 y 100.000 muestras, cuántas se aceptaron y el error frente al valor exacto.
4. Pregunta con tu propia evidencia, por ejemplo un retraso en un día sin tráfico:

```
python -m cap11 --evidencia "Retraso=si,Trafico=no"
```

**Qué observar:** las cifras son las del capítulo y las de los laboratorios: con el retraso, la avería sube de 0,05 a 0,183, la lluvia a 0,368 y el tráfico a 0,741; con el retraso y la lluvia, la avería baja a 0,102. El muestreo acepta solo una de cada cuatro muestras (las que tienen retraso): con 100 muestras usa 25 y estima 0,20; con 10.000 usa 2.547 y se acerca a 0,185. Más muestras no siempre achican el error de una corrida a la siguiente, pero en promedio sí. Con `Trafico=no`, la avería sube a 0,4865: si no hubo tráfico, algo tiene que explicar el retraso.

## Explicar descartando (*explaining away*)

Vuelve al martes del retraso. Inés ya sabe que R-1 llegó tarde y que, por eso, la avería subió a 18,3 %. Entonces el jefe de operaciones le cuenta que ese martes llovió. Nadie revisó el robot, y la lluvia no tiene ninguna flecha hacia la avería. Aun así, la probabilidad de avería baja a 10,2 %.

> **Imagínalo así.** Llegas a casa y el pasto del jardín está mojado. Puede ser que llovió o que alguien dejó el aspersor encendido. Entonces ves que la calle y los techos de los vecinos también están mojados: llovió. Ya no sospechas tanto del aspersor, aunque nadie te dijo nada sobre él. La lluvia explicó el pasto mojado, y la otra explicación dejó de hacer falta.

Esto es **explicar descartando** (*explaining away*), y es la firma del patrón colisionador: dos causas independientes de un mismo efecto. Mientras no se observa el efecto, las causas no tienen nada que ver entre sí. En cuanto se observa, compiten por explicarlo: confirmar una hace menos necesaria la otra, y descartar una hace más probable la otra. Con los números del código del curso:

*Diagrama: **Explicar descartando, en cinco escenarios.** Barras de P(Avería) según lo que se sabe: sin evidencia, 5 %; R-1 llegó tarde, 18,3 %; tarde y llovió, 10,2 %; tarde y hubo tráfico, 7,7 %; tarde y no hubo tráfico, 48,6 %. La línea punteada marca el 18,3 % del retraso solo: la lluvia y el tráfico bajan la barra porque explican el retraso, y la falta de tráfico la sube porque deja a la avería como la explicación que queda.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html#11-diagrama-5))

- Sin evidencia, P(Avería) = 5 %.
- R-1 llegó tarde: 18,3 %.
- Llegó tarde y llovió: 10,2 %. La lluvia explica el retraso por medio del tráfico.
- Llegó tarde y hubo tráfico: 7,7 %. El tráfico lo explica todavía mejor, porque es la causa directa.
- Llegó tarde y no llovió: 23,0 %. Una explicación posible se cayó.
- Llegó tarde y no hubo tráfico: 48,6 %. Casi la mitad: sin tráfico, la avería es una de las pocas explicaciones que quedan.

Los factores de certeza del capítulo 10 no pueden hacer esto. Cada regla aporta su evidencia por separado, como si todo fuera independiente, y nada en la combinación permite que una conclusión sobre la lluvia baje la certeza de una avería. Fue exactamente el problema que Inés vio en el sistema experto cuando la obra y la lluvia llegaron juntas. Las personas sí razonamos así, sin esfuerzo: cuando encontramos una buena explicación, dejamos de buscar otras.

> **Laboratorio interactivo: Explicar descartando en vivo: observa el retraso, luego la lluvia, y mira cómo baja la sospecha de avería**
>
> Recorre los botones del 1 al 6 y sigue la barra rosa de la avería: sube con el retraso, baja con la lluvia o el tráfico y sube mucho cuando se descarta la explicación común. Después mueve «cuánto atasca la lluvia» hasta 0,99 y vuelve al escenario 3: ¿baja más o menos la avería que antes? Lleva «P(Retraso | Tráfico, sin avería)» a 0,05: si el tráfico casi nunca causa retraso, ¿todavía lo explica?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html#11-lab-2

## Modelos en el tiempo, en una línea: cadenas de Markov y modelos ocultos (el filtro de Kalman está en Robótica)

La red del retraso describe un instante. Pero el estado de una calle cambia a lo largo del día, y R-1 lo observa una y otra vez con un sensor que se equivoca. Para eso, la misma idea se repite en el tiempo. Una **cadena de Markov** (*Markov chain*) es una secuencia de estados en la que cada uno depende solo del anterior: el tráfico de las 10 depende del de las 9, no del de las 8. Es la misma suposición de Markov de los procesos de decisión del curso [Aprendizaje por refuerzo](https://aaramirez.github.io/aprendizaje-por-refuerzo/02-procesos-de-decision-de-markov.html), que agregan acciones y recompensas.

Cuando el estado no se ve directamente, el modelo se llama **modelo oculto de Markov** (*hidden Markov model*, HMM): el tráfico real de la calle es oculto, y lo que R-1 recibe cada minuto es una lectura de su sensor, que acierta casi siempre pero no siempre. Con un HMM se responden cuatro preguntas: el **filtrado** (*filtering*, cómo está la calle ahora), la **predicción** (*prediction*, cómo estará en diez minutos), el **suavizado** (*smoothing*, cómo estaba hace media hora, con todo lo que se vio después) y la **explicación más probable** (*most likely explanation*), la secuencia de estados que mejor explica las lecturas, que calcula el algoritmo de Viterbi. Los HMM fueron durante décadas la base del reconocimiento de voz.

*Diagrama: **Un modelo oculto de Markov desplegado en el tiempo.** Arriba, una fila de nodos para el tráfico real de una calle a las 9:00, 9:05, 9:10 y 9:15, cada uno con una flecha al siguiente (la transición). Abajo, una fila de nodos para la lectura del sensor de R-1 en cada instante, con una flecha desde el estado real (la observación). Los estados están en gris porque no se ven; las lecturas, en color, porque son la evidencia. Es una red bayesiana con la misma forma repetida.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/11-redes-bayesianas.html#11-diagrama-6))

Un HMM es una red bayesiana con la misma forma repetida en cada instante; la generalización a varias variables por instante se llama **red bayesiana dinámica** (*dynamic Bayesian network*). Y cuando el estado es continuo, como la posición de un robot en metros, y el ruido es gaussiano, el filtrado se hace con el **filtro de Kalman** (*Kalman filter*), que guía a robots, aviones y teléfonos. Está en el curso [Robótica](https://aaramirez.github.io/robotica/temario.html).

> **Un caso real.** A mediados de los años 90, Microsoft incluyó en Windows asistentes de solución de problemas, como el de impresión, que preguntaban al usuario y sugerían qué revisar. Por dentro había redes bayesianas. David Heckerman, John Breese y Koos Rommelse describieron el método en 1995: una red relaciona las fallas posibles (el cable, el controlador, la cola de impresión, el papel) con lo que el usuario puede observar o probar. En cada paso, el sistema elige la pregunta o la prueba que más reduce la incertidumbre por unidad de costo, un cálculo que el capítulo 12 llama valor de la información. Cuando el usuario responde, la red se actualiza, y una falla confirmada explica los síntomas y descarta las demás, como la lluvia con la avería. La misma idea vive hoy en sistemas de diagnóstico técnico y de detección de fraude, donde el modelo tiene que explicar por qué sospecha.

> **En la práctica.** **El martes del retraso, resuelto.** Inés le mostró al jefe de operaciones la red con la evidencia del martes: R-1 llegó tarde, y llovió. La sospecha de avería quedó en 10 %, la mitad que con el retraso solo. «No vale la pena mandarlo al taller por esto», concluyó él. Una semana después, R-1 volvió a llegar tarde, en un día seco y con el tráfico registrado como fluido. La red marcó 49 % de avería, y esta vez sí fue al taller: un rodamiento gastado. Inés agregó a la red un nodo nuevo, la lectura de vibración de los motores, para que la próxima vez la evidencia llegara antes que el retraso. Lo que no podía hacer la red era decidir si convenía revisar a R-1 antes de salir o arriesgarse. Para eso hacía falta ponerle precio a cada resultado.

## La idea clave

La lógica no alcanza cuando las reglas tienen excepciones, las causas no se conocen todas y los sensores fallan; la probabilidad mide cuánto cree el agente. La regla de Bayes da vuelta el conocimiento de la causa al efecto para razonar del efecto a la causa, pero la tabla conjunta crece como 2ⁿ. La independencia condicional la achica: una red bayesiana escribe solo las dependencias directas, con un grafo dirigido acíclico y una tabla pequeña por nodo, y la conjunta es el producto de esas tablas. Con la red del retraso, la inferencia por enumeración calcula que ver el retraso sube la avería de 5 % a 18,3 %, y que saber que llovió la baja a 10,2 %: dos causas de un mismo efecto compiten por explicarlo. La inferencia exacta es NP-difícil en general, y por eso existen la eliminación de variables y el muestreo; en el tiempo, la misma idea da las cadenas de Markov y los modelos ocultos. Una red bayesiana representa qué depende de qué y actualiza todas las creencias con cada evidencia.

## Pruébate

### Pruébate

- **¿Cuáles son las tres razones por las que la lógica no alcanza para razonar sobre el retraso de R-1?**
  Respuesta: Pereza (no se pueden escribir todas las excepciones), ignorancia teórica (no se conocen todas las causas) e ignorancia práctica (aunque se conocieran, no se pueden observar todas).
- **Con P(Retraso | Avería) = 0,915, P(Avería) = 0,05 y P(Retraso) = 0,25, ¿cuánto vale P(Avería | Retraso)?**
  Respuesta: 0,915 × 0,05 / 0,25 = 0,183, por la regla de Bayes.
- **¿Cuántos números independientes tiene la tabla conjunta de 10 variables binarias? ¿Y una red bayesiana de 10 variables con a lo sumo dos padres cada una?**
  Respuesta: La conjunta, 2¹⁰ − 1 = 1.023. La red, como mucho 10 · 2² = 40.
- **¿Qué significa que no haya una flecha de Lluvia a Retraso en la red?**
  Respuesta: Que la lluvia influye en el retraso solo a través del tráfico: conociendo el tráfico, saber si llovió no cambia la probabilidad del retraso (independencia condicional).
- **¿Por qué observar la lluvia baja la probabilidad de avería, si no hay ninguna flecha entre ellas?**
  Respuesta: Porque las dos explican el retraso, que ya se observó (patrón colisionador). La lluvia, a través del tráfico, explica el retraso, y la avería deja de ser necesaria: es explicar descartando.
- **¿Qué hace el muestreo por rechazo y cuál es su debilidad?**
  Respuesta: Genera situaciones al azar con las tablas de la red, descarta las que contradicen la evidencia y cuenta en las restantes. Su debilidad es que, si la evidencia es poco probable, descarta casi todas las muestras.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el muestreo de Gibbs y por qué no desperdicia muestras como el muestreo por rechazo?
   Pista: busca «Gibbs sampling Bayesian network Markov blanket».
2. ¿Qué es la manta de Markov (*Markov blanket*) de un nodo y por qué basta para predecirlo?
   Pista: busca «Markov blanket parents children co-parents».
3. ¿Qué es un clasificador bayesiano ingenuo (*naive Bayes*) y qué independencia supone?
   Pista: busca «naive Bayes spam filter conditional independence».
4. ¿En qué se diferencia una red bayesiana de un modelo causal, y qué es el operador *do* de Pearl?
   Pista: busca «Pearl do-calculus intervention vs observation».
5. ¿Qué es el algoritmo del árbol de uniones (*junction tree*) y cuándo hace exacta la inferencia en redes con ciclos no dirigidos?
   Pista: busca «junction tree algorithm Lauritzen Spiegelhalter 1988».

## Para saber más

### Para saber más

- [Bayesian Networks: A Model of Self-Activated Memory for Evidential Reasoning](https://ftp.cs.ucla.edu/pub/stat_ser/r43-1985.pdf) · el artículo de Judea Pearl (1985) que les dio nombre, en inglés
- [bnlearn: Bayesian Network Repository](https://www.bnlearn.com/bnrepository/) · redes bayesianas reales (médicas, de seguros, de diagnóstico) para descargar y estudiar, en inglés
- [pgmpy](https://pgmpy.org/) · biblioteca de Python para redes bayesianas, con inferencia exacta y aproximada, en inglés
