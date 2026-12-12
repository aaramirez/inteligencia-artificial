---
titulo: "Qué es la inteligencia artificial: de Dartmouth al agente racional"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 01 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Qué es la inteligencia artificial: de Dartmouth al agente racional

*Antes de buscar rutas o deducir hechos hay que ponerse de acuerdo en qué se busca. Este capítulo presenta cuatro maneras de definir la inteligencia artificial, su historia de entusiasmos y decepciones, y la idea que ordena el resto del curso: el agente racional. También presenta a R-1, el robot de reparto que recorre el curso, y a Inés Calderón, la ingeniera que lo programa.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html.

## Pensar como humano, actuar como humano, pensar racionalmente, actuar racionalmente

Inés Calderón es ingeniera de software en Reparto Ejemplo, una empresa ficticia que lleva paquetes de tiendas a casas. La empresa compró un robot de reparto autónomo, **R-1**, una caja con ruedas del tamaño de una maleta que circula por las calles de una ciudad de cuadras regulares. El robot ya sabe moverse: tiene motores, frenos, cámaras y un mapa. Lo que no sabe es **decidir**: por qué calle ir, en qué orden entregar, qué hacer si una calle está cerrada o si se le acaba la batería. Esa es la tarea de Inés, y la de este curso.

Cuando el jefe de operaciones le preguntó «¿entonces el robot va a tener inteligencia artificial?», Inés le pidió que antes le dijera qué entendía por eso. No es una evasiva: el campo lleva setenta años discutiendo la definición, y la respuesta cambia lo que se construye.

> **Imagínalo así.** Piensa en cómo calificarías a un nuevo repartidor humano. Podrías mirar si razona como un repartidor experto (si piensa «a esta hora la avenida está llena, mejor voy por atrás»), o si simplemente se comporta como uno, sin importar cómo lo decide. También podrías pedirle que siga las reglas de un manual al pie de la letra, o juzgarlo solo por los resultados: paquetes entregados a tiempo, sin accidentes y gastando poco. Son cuatro varas de medir distintas, y cada una produce un repartidor distinto.

Las definiciones de **inteligencia artificial** (*artificial intelligence*, IA), el campo que estudia cómo construir máquinas que hagan cosas que llamaríamos inteligentes, se ordenan en dos ejes. El primero pregunta si importa lo que la máquina **piensa** (su proceso interno) o lo que **hace** (su conducta). El segundo pregunta contra qué se compara: contra las **personas**, con sus aciertos y errores, o contra un ideal de **racionalidad**, hacer lo correcto según lo que se sabe. Stuart Russell y Peter Norvig, autores del libro de referencia del campo, usan estos dos ejes para ordenar cuatro enfoques:

- **Pensar como humano.** Construir programas cuyo razonamiento imite el de las personas, paso a paso. Es el proyecto de la **ciencia cognitiva** (*cognitive science*), que une psicología, lingüística y computación. Allen Newell y Herbert Simon compararon en los años sesenta las huellas de su programa GPS (*General Problem Solver*, solucionador general de problemas) con lo que decían en voz alta personas que resolvían los mismos acertijos.
- **Actuar como humano.** Que la conducta sea indistinguible de la de una persona, sin importar cómo se produce por dentro. Es la idea de la prueba de Turing, que viene en la sección siguiente.
- **Pensar racionalmente.** Razonar con las **leyes del pensamiento** (*laws of thought*): la lógica, desde los silogismos de Aristóteles hasta la lógica matemática del siglo XIX. Si el conocimiento se escribe en lógica, un programa puede deducir conclusiones correctas. Es la tradición **logicista** (*logicist*), y la Parte 3 del curso trabaja con ella.
- **Actuar racionalmente.** Hacer lo que más conviene, según lo que se sabe, para lograr un objetivo. Deducir bien ayuda, pero no siempre alcanza: a veces hay que actuar sin certezas, o tan rápido que no hay tiempo de deducir nada (retirar la mano de una plancha caliente es racional y no pasa por un silogismo).

*Diagrama: **Las cuatro maneras de definir la IA.** Las columnas separan el patrón con que se compara (a la izquierda, las personas; a la derecha, la racionalidad) y las filas, qué se mira (arriba, cómo piensa; abajo, cómo actúa). Cada casilla tiene su pregunta, su tradición y un ejemplo con el robot de reparto. La casilla de abajo a la derecha, resaltada, es el enfoque que adopta el curso: el agente racional. Las flechas recuerdan que se apoya en las otras: usa la lógica cuando sirve y aprende de cómo resuelven las personas.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html#01-diagrama-1))

El curso adopta el cuarto enfoque, el del **agente racional** (*rational agent*). Tiene dos ventajas. Es más general que «pensar racionalmente», porque la deducción lógica es una forma de actuar bien, pero no la única. Y se puede medir: «racional» se define con matemática (elegir la acción que maximiza un desempeño esperado), mientras que «humano» es un patrón difícil de precisar, que además incluye errores que nadie quiere copiar en un robot que cruza calles.

## La prueba de Turing y sus críticas

En octubre de 1950, el matemático británico Alan Turing publicó en la revista de filosofía *Mind* el artículo «Computing Machinery and Intelligence». Empieza con una pregunta, «¿pueden pensar las máquinas?», y la descarta enseguida por imprecisa: habría que definir «máquina» y «pensar», y cualquier definición se volvería una encuesta de opiniones. En su lugar propone un juego que se puede jugar de verdad.

Turing lo llamó **juego de la imitación** (*imitation game*); hoy se conoce como **prueba de Turing** (*Turing test*). Un interrogador conversa por escrito, sin ver ni oír a nadie, con dos interlocutores escondidos: uno es una persona y el otro una máquina. Puede preguntar lo que quiera. Si después de la conversación no logra distinguir cuál es cuál con más acierto que si tirara una moneda, la máquina pasó la prueba.

*Diagrama: **La prueba de Turing como un intercambio de mensajes.** A la izquierda, el interrogador; a la derecha, detrás de una pared, una persona (B) y una máquina (A), que el interrogador solo conoce por sus etiquetas. ① El interrogador manda una pregunta escrita a los dos; la suma es uno de los ejemplos del propio artículo de Turing. ② y ③ Cada uno responde por escrito: la máquina intenta pasar por persona (en el ejemplo de Turing tarda en responder y la suma tiene un error, 105.621 en lugar de 105.721, como lo tendría la de una persona apurada) y la persona intenta ayudar al interrogador a acertar. ④ Se repite durante unos minutos. ⑤ Al final, el interrogador dice cuál cree que es la máquina. La barra de la derecha marca la condición del juego: solo pasa texto, nunca la voz ni la apariencia.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html#01-diagrama-2))

La idea tiene una virtud enorme: cambia una pregunta filosófica por una prueba de conducta. Turing incluso arriesgó una predicción: que hacia el año 2000 habría máquinas con unos 10⁹ bits de memoria capaces de jugar tan bien que un interrogador promedio no tendría más del 70 % de probabilidad de identificarlas tras cinco minutos de preguntas. El resto del artículo responde nueve objeciones, entre ellas la de Lady Lovelace («una máquina solo hace lo que se le ordena»).

Las críticas llegaron por tres lados.

- **Engañar no es pensar.** En 1966, Joseph Weizenbaum, del MIT, escribió ELIZA, un programa que imitaba a un psicoterapeuta devolviendo las frases del usuario como preguntas («dices que estás triste; ¿por qué estás triste?»). No entendía nada: buscaba palabras clave y aplicaba plantillas. Aun así, algunas personas le contaban intimidades y se convencían de que las comprendía. Weizenbaum quedó tan inquieto que dedicó años a advertir contra esa ilusión, que hoy se llama **efecto ELIZA** (*ELIZA effect*).
- **La habitación china.** En 1980, el filósofo John Searle propuso un experimento mental: una persona que no sabe chino está encerrada en una habitación con un manual de reglas que dice qué símbolos devolver para cada símbolo que entra. Desde afuera, sus respuestas en chino son perfectas; adentro, nadie entiende una palabra. Para Searle, manipular símbolos según reglas, que es lo que hace un programa, no basta para entender. El argumento sigue discutiéndose: muchos responden que el que entiende es el sistema completo, persona más manual.
- **No es una buena meta de ingeniería.** Russell y Norvig lo resumen con una comparación: los ingenieros aeronáuticos no definen su meta como «hacer máquinas que vuelen tan parecido a las palomas que engañen a otras palomas». Se estudia la aerodinámica, no la imitación. Del mismo modo, la mayoría de los investigadores de IA dedica poco esfuerzo a pasar la prueba de Turing y mucho a entender cómo se actúa bien.

La prueba sobrevivió como idea y como competencia. El premio Loebner la organizó cada año entre 1991 y 2019, con jueces que conversaban unos minutos con programas y personas. Y con los modelos de lenguaje actuales la pregunta volvió a ponerse seria: hoy un sistema conversacional puede engañar a muchos interrogadores en una charla corta, y justamente por eso queda claro que conversar bien y entender no son lo mismo. Cómo funcionan esos modelos se explica en [Modelos de IA](https://aaramirez.github.io/modelos-de-ia/temario.html).

### Práctica (en el navegador): Conversa con ELIZA y busca la plantilla

Vas a hablar unos minutos con una reconstrucción de ELIZA que corre en el navegador, sin registro, y a descubrir sus reglas.

1. Abre la recreación de Anthony Hay, [anthay.github.io/eliza.html](https://anthay.github.io/eliza.html), que reproduce el ELIZA de 1966 con su guion «DOCTOR» a partir del código original recuperado de los archivos del MIT. Responde en inglés y en mayúsculas, como las terminales de la época.
2. Escribe frases sobre ti: «I am tired», «My mother does not listen to me», «I feel sad today». Anota qué te responde.
3. Escribe ahora frases sin palabras clave: «The robot turns left at the corner» o «Blue twelve because Tuesday».
4. Repite exactamente la misma frase tres veces.

**Qué observar:** ELIZA transforma tu frase con plantillas: cambia «I am» por «you are», toma lo que viene después de «my» y lo devuelve en una pregunta, y ante palabras como «mother» salta a frases sobre la familia. Cuando no encuentra ninguna palabra clave responde con frases comodín («Please go on», «Tell me more»), y si repites la frase, rota entre unas pocas respuestas. Es conducta que parece humana durante un minuto, sin ningún modelo del mundo detrás: exactamente lo que criticaban Weizenbaum y Searle.

## Dartmouth (1956), el entusiasmo simbólico y los inviernos de la IA

El nombre del campo tiene fecha. El 31 de agosto de 1955, cuatro investigadores, John McCarthy (del Dartmouth College), Marvin Minsky (de Harvard), Nathaniel Rochester (de IBM) y Claude Shannon (de los Laboratorios Bell), firmaron una propuesta para la Fundación Rockefeller. Pedían financiar «un estudio de dos meses, con diez personas, sobre la inteligencia artificial» durante el verano de 1956 en el Dartmouth College, en Hanover (Nuevo Hampshire, Estados Unidos). Fue la primera vez que se usó la expresión **inteligencia artificial** en un documento.

La propuesta se apoyaba en una conjetura atrevida: que todo aspecto del aprendizaje, o cualquier otro rasgo de la inteligencia, se puede describir con tanta precisión que una máquina pueda simularlo. Enumeraba siete problemas: las computadoras automáticas, cómo programarlas para usar el lenguaje, las redes de neuronas, la teoría del tamaño de un cálculo, la automejora, las abstracciones y el papel del azar en la creatividad. Y confiaba en que un grupo bien elegido podría lograr «un avance significativo» en uno o más de ellos «en un verano».

El taller se hizo en el verano de 1956. Los participantes entraban y salían durante semanas, pero allí se encontraron quienes dirigirían el campo durante dos décadas, y allí Newell y Simon mostraron el **Logic Theorist** (teórico de la lógica), un programa que demostraba teoremas de lógica de los *Principia Mathematica* de Whitehead y Russell.

*Diagrama: **Primaveras e inviernos de la IA.** El eje horizontal es el tiempo, de 1950 a hoy; la curva, que es cualitativa y no mide nada exacto, sube con el entusiasmo y la financiación y baja con las decepciones. Las franjas verdes son las épocas de optimismo (la de los programas simbólicos después de Dartmouth, la de los sistemas expertos en los ochenta y la del aprendizaje profundo desde 2012) y las grises, los dos inviernos (hacia 1974-1980 y 1987-1993). Debajo del eje, los hitos que explican cada subida y cada caída: Dartmouth, los informes ALPAC y Lighthill, XCON, el derrumbe del mercado de las máquinas Lisp, Deep Blue, la red de ImageNet de 2012 y ChatGPT.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html#01-diagrama-3))

### La primera primavera: «en veinte años»

Los primeros años fueron de resultados que deslumbraban. El programa de damas de Arthur Samuel, en IBM, mejoraba jugando contra sí mismo (1959). El GPS de Newell y Simon resolvía acertijos con un método general, el **análisis de medios y fines** (*means-ends analysis*): comparar el estado actual con la meta y elegir una acción que achique la diferencia. McCarthy inventó en 1958 el lenguaje **Lisp**, que dominaría la IA durante treinta años. En el Instituto de Investigación de Stanford (SRI), entre 1966 y 1972, el robot **Shakey** combinó cámaras, un planificador y búsqueda de rutas; de ese proyecto salió en 1968 el algoritmo A*, que es el tema del capítulo 4, y el planificador STRIPS, del capítulo 13.

El optimismo era proporcional: Simon escribió en 1965 que «las máquinas serán capaces, en veinte años, de hacer cualquier trabajo que pueda hacer un hombre».

### El primer invierno

No bastaba. Tres obstáculos aparecieron a la vez:

- **La explosión combinatoria** (*combinatorial explosion*). Un programa que prueba todas las combinaciones funciona con diez piezas y se vuelve imposible con cien, porque el número de casos crece de forma exponencial. Es el tema central de la Parte 2.
- **La falta de conocimiento.** Los traductores automáticos de los años cincuenta reemplazaban palabras con un diccionario y una gramática. Un informe del gobierno de Estados Unidos (ALPAC, 1966) concluyó que no había perspectivas a corto plazo y la financiación se cortó: traducir exige saber de qué se habla.
- **Los límites de las primeras redes neuronales.** En 1969, Minsky y Seymour Papert publicaron *Perceptrons*, un análisis de lo que no podía aprender un perceptrón de una sola capa. Las redes neuronales casi desaparecieron por quince años.

En 1973, el matemático James Lighthill entregó al gobierno británico un informe que concluía que la IA no había cumplido sus promesas fuera de problemas de juguete. El Reino Unido recortó casi todo el financiamiento y en Estados Unidos la agencia DARPA hizo lo propio. Así empezó el primer **invierno de la IA** (*AI winter*), como se llama a los períodos de desencanto y fondos escasos.

### Sistemas expertos y segundo invierno

La salida fue cambiar de estrategia: en lugar de métodos generales que razonan desde cero, programas con mucho conocimiento de un tema estrecho. Así nacieron los **sistemas expertos** (*expert systems*), que el capítulo 10 desarrolla: MYCIN, en Stanford, recomendaba antibióticos para infecciones de la sangre con unos cientos de reglas escritas a partir de entrevistas con médicos; XCON (llamado al principio R1) configuraba desde 1980 los pedidos de computadoras VAX en la empresa Digital Equipment. En 1982, Japón lanzó su proyecto de la Quinta Generación de computadoras, basado en programación lógica, y Estados Unidos y Europa respondieron con programas propios. A mediados de los ochenta, cientos de empresas vendían herramientas para sistemas expertos y máquinas especializadas para correr Lisp.

En 1987 el mercado de esas máquinas se derrumbó, superado por estaciones de trabajo y computadoras personales más baratas. Los sistemas expertos resultaron caros de mantener, frágiles ante casos que nadie había previsto e incapaces de aprender: cada regla había que sacársela a un experto en entrevistas. La Quinta Generación terminó en 1992 sin cumplir sus metas. Fue el segundo invierno.

### Lo que vino después

Desde los años noventa la IA se volvió más modesta y más matemática. Adoptó la probabilidad para razonar con incertidumbre (las redes bayesianas del capítulo 11), la teoría de la decisión (capítulo 12) y el aprendizaje estadístico. Los éxitos fueron llegando sin tanta fanfarria: en 1997 Deep Blue, de IBM, venció al campeón mundial de ajedrez Garry Kasparov con búsqueda adversaria (capítulo 6); en 2005 el vehículo Stanley, de la Universidad de Stanford, ganó el desafío de DARPA recorriendo 212 km de desierto sin conductor. Y desde 2012, cuando una red neuronal profunda ganó por amplio margen la competencia de reconocimiento de imágenes ImageNet, vino la primavera más larga, la del aprendizaje profundo y, después, la de los modelos de lenguaje.

> **Laboratorio interactivo: Línea de tiempo interactiva de la IA**
>
> Filtra los hitos por enfoque (simbólico, estadístico o los que mezclan los dos) y toca cada uno para leer qué pasó y por qué importa. Las franjas de fondo marcan las primaveras y los inviernos. Mira en qué época domina cada tradición y cuándo empiezan a cruzarse.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html#01-lab-1

## IA simbólica frente a IA estadística: dos tradiciones que hoy se mezclan

La historia anterior esconde una pelea de fondo entre dos maneras de construir inteligencia.

La **IA simbólica** (*symbolic AI*), apodada a veces con cariño GOFAI (*Good Old-Fashioned AI*, la IA de toda la vida), representa el conocimiento con **símbolos** legibles (`calle_cerrada(5, 3)`, `entregado(paquete_A)`) y razona manipulándolos con reglas explícitas: búsqueda, lógica, planificación. Newell y Simon la formularon en 1976 como la **hipótesis del sistema de símbolos físicos** (*physical symbol system hypothesis*): un sistema que manipula símbolos tiene los medios necesarios y suficientes para la acción inteligente general.

La **IA estadística** o **conexionista** (*connectionist*) no escribe el conocimiento: lo **aprende** de datos. Un modelo con millones de parámetros numéricos (hoy, casi siempre una red neuronal) ajusta esos números para reproducir ejemplos, y el conocimiento queda repartido en ellos, sin una regla que se pueda leer.

*Diagrama: **Dos tradiciones para el mismo problema: ¿por dónde va R-1?** A la izquierda, la IA simbólica: el mapa se escribe como un grafo de cruces y calles con sus costos, y un algoritmo de búsqueda recorre ese grafo y devuelve una ruta con su justificación. A la derecha, la IA estadística: un modelo recibe miles de recorridos registrados y aprende a imitarlos, sin un mapa explícito. Abajo, la fila de comparación: qué necesita cada una (conocimiento escrito o datos), qué garantiza (una ruta óptima demostrable o un buen promedio) y qué explica (cada paso o casi nada).* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html#01-diagrama-4))

|  | IA simbólica | IA estadística |
|---|---|---|
| El conocimiento | Lo escribe una persona: reglas, mapas, acciones | Lo aprende el modelo de los datos |
| Necesita | Una buena formulación del problema | Muchos ejemplos |
| Es fuerte en | Garantías, explicación, pocos datos, razonar en varios pasos | Percepción (ver, oír, leer), patrones difusos |
| Es débil en | Casos que nadie escribió, ruido, percepción | Garantías, explicar sus decisiones, casos raros |
| En el robot | Busca la ruta en el mapa | Reconoce un semáforo en la cámara |

Las dos tradiciones se pelearon durante décadas por fondos y prestigio, pero hoy se mezclan en casi cualquier sistema serio. Un robot de reparto real usa redes neuronales para ver (¿eso es un peatón o un poste?) y búsqueda para decidir por dónde ir. AlphaGo, en 2016, combinó redes neuronales con búsqueda de árbol Monte Carlo (capítulo 6). Y los agentes con modelos de lenguaje que se popularizaron desde 2023 usan el modelo para proponer ideas y herramientas simbólicas (planificadores, verificadores, bases de datos) para comprobarlas, como muestra el capítulo 14.

Este curso se ocupa de la tradición simbólica y de sus herramientas para la incertidumbre. El aprendizaje automático está en [Aprendizaje automático](https://aaramirez.github.io/aprendizaje-estadistico/temario.html) y las redes neuronales en [Aprendizaje profundo](https://aaramirez.github.io/aprendizaje-profundo/temario.html). El curso hermano [Aprendizaje por refuerzo](https://aaramirez.github.io/aprendizaje-por-refuerzo/temario.html) tiene su propio robot, en un almacén, que **aprende** a moverse probando y equivocándose; R-1, en cambio, **planifica**: no aprende nada, recibe un mapa y razona sobre él.

## El agente racional: percepciones, acciones y medida de desempeño

Un **agente** (*agent*) es cualquier cosa que percibe su entorno mediante **sensores** (*sensors*) y actúa sobre él mediante **actuadores** (*actuators*). Una persona es un agente (ojos y oídos; manos y voz), un termostato también (un termómetro; un interruptor) y R-1 también: sus sensores son las cámaras, el GPS, el nivel de batería y la radio por la que recibe pedidos; sus actuadores, los motores, los frenos y la compuerta por la que entrega el paquete.

Lo que el agente recibe en un instante es una **percepción** (*percept*), y toda la historia de lo que ha percibido es su **secuencia de percepciones** (*percept sequence*). Lo que el agente hace en cada momento depende solo de esa secuencia y de lo que ya sabía. Matemáticamente, la conducta del agente es una **función del agente** (*agent function*) que asigna a cada secuencia de percepciones una acción; el **programa del agente** (*agent program*) es el código que la implementa en una máquina concreta. El capítulo 2 muestra varias maneras de escribir ese programa.

*Diagrama: **El ciclo percibir-decidir-actuar de R-1.** A la izquierda, el entorno (la ciudad, con sus calles, el tráfico y los clientes); a la derecha, el agente, dividido en sensores, programa y actuadores. ① Los sensores captan una percepción: «estoy en el cruce (2, 2), batería al 64 %, la calle al este está cerrada». ② El programa la combina con lo que ya sabe (el mapa, los pedidos) y elige una acción. ③ Los actuadores la ejecutan: «avanzar al sur». ④ El entorno cambia y el ciclo vuelve a empezar. Abajo, aparte, la medida de desempeño: la califica alguien de afuera mirando cómo cambió el mundo, no el robot.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html#01-diagrama-5))

¿Cuándo hace el agente «lo correcto»? Aquí entra la pieza clave: la **medida de desempeño** (*performance measure*), el criterio con que se califica la secuencia de estados del mundo que produjo el agente. Lo importante es que **la define quien diseña el sistema, no el agente**, y que mide el **mundo**, no lo que el agente cree. Para R-1 podría ser «paquetes entregados en la ventana prometida», «metros recorridos», «energía gastada», «riesgo de accidente» o una mezcla de todo.

Con eso, Russell y Norvig dan la definición que usa el curso:

> Un **agente racional** elige, para cada secuencia de percepciones posible, la acción que se espera que maximice su medida de desempeño, dada la evidencia que aportan sus percepciones y el conocimiento que el agente tenga incorporado.

Cada palabra de la definición importa:

- **«Se espera».** Racional no es omnisciente. Si R-1 elige la mejor calle según lo que sabe y un camión se queda atravesado justo después, no fue irracional: actuó bien con la información que tenía. Racional maximiza el desempeño **esperado**; el perfecto maximizaría el real, y eso exige ver el futuro.
- **«Dada la evidencia».** El agente responde por lo que percibe y por lo que **podría** percibir. Si mirar el estado del tráfico cuesta poco y el robot sale sin mirar, no es racional: recoger información también es una acción. El capítulo 12 pone precio a esa información.
- **«Conocimiento incorporado».** Un agente que depende solo de lo que le escribió su diseñador, sin aprender nada de su experiencia, tiene poca **autonomía** (*autonomy*). R-1 empieza así a propósito: todo lo que sabe se lo da Inés, y el curso se concentra en qué puede hacer un agente con ese conocimiento.

La consecuencia más práctica es que **cambiar la medida de desempeño cambia la conducta racional**. En la ciudad de R-1, las calles del centro tienen más tráfico y se recorren más despacio. Si al robot solo se le pide llegar rápido, la ruta racional rodea por las avenidas del borde, aunque sean más cuadras; si se le pide gastar poca batería, que depende de las cuadras recorridas, la ruta racional cruza el centro en línea casi recta; si se castiga el riesgo de circular entre el tráfico, evita el centro a cualquier precio. El robot es el mismo y el mapa es el mismo: lo que cambia es qué significa «lo mejor». Russell y Norvig lo resumen en un consejo: diseña la medida según lo que quieres que pase en el mundo, no según cómo crees que debería comportarse el agente. Una aspiradora a la que se paga por «suciedad recogida» puede aprender a tirar la basura al piso para volver a recogerla.

*Diagrama: **La ciudad de R-1: el mundo que recorre el curso.** Cada punto es un cruce, con coordenadas (x, y): x crece hacia el este y y hacia el sur, así que el depósito de Reparto Ejemplo, dibujado como una casita, está en la esquina noroeste, (0, 0); en la terminal, el código de ejemplo lo marca con @. Las líneas son calles de doble sentido y su color y su número dicen cuántos minutos tarda el robot en recorrerlas: 1 en las avenidas del borde (verde), 2 en el anillo del medio (ámbar) y 3 en el centro, donde hay más tráfico (rosa). Las seis entregas del día van con letra, de A a F, y la estación de recarga (R) está en el borde este. Las X son calles cerradas: tres de ellas, por una obra, separan el depósito de la entrega A. Es el mapa que usan todas las figuras, los laboratorios y el código de ejemplo del curso.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html#01-diagrama-6))

> **Laboratorio interactivo: Cambia la medida de desempeño de R-1**
>
> Elige un punto de entrega y mueve los pesos de la medida de desempeño: minutos de viaje, cuadras recorridas (la batería) y cuadras por el centro (el riesgo). El robot calcula la ruta que mejor califica con esa medida y la lectura muestra cuánto cuesta en cada criterio. La ruta «racional» cambia aunque el mapa y el robot sean los mismos.
>
> La medida suma cada criterio por su peso: cuanto más baja la suma, mejor. El robot busca la ruta de suma mínima con búsqueda de costo uniforme (capítulo 3).
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html#01-lab-2

### Práctica (en la terminal): Descarga el código de ejemplo y compara cuatro medidas de desempeño

Vas a bajar el código de ejemplo del curso, dibujar la ciudad en la terminal y buscar la mejor ruta del depósito a la entrega E con cuatro medidas distintas. Necesitas Python 3.11 o más reciente; el código usa solo la biblioteca estándar, así que el entorno virtual queda listo para las prácticas que más adelante instalen algo.

```
# Windows (PowerShell)
cd $HOME
curl.exe -L -o iacl-ejemplo.zip https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip
Expand-Archive iacl-ejemplo.zip -DestinationPath .
cd iacl-ejemplo
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m mundo.ciudad --resumen

# macOS y Linux
cd ~
curl -L -o iacl-ejemplo.zip https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip
unzip iacl-ejemplo.zip
cd iacl-ejemplo
python3 -m venv .venv
source .venv/bin/activate
python3 -m mundo.ciudad --resumen
```

1. Mira el dibujo: `@` es el depósito, `R` la recarga, las letras son las entregas, el número entre dos cruces es el costo de la calle en minutos y `X` es una calle cerrada.
2. Guarda este programa como `medida.py` dentro de la carpeta `iacl-ejemplo`:

```
"""¿Qué ruta es «racional»? Depende de la medida de desempeño (capítulo 01).

Busca la mejor ruta del depósito a la entrega E con cuatro medidas distintas y las compara.
Uso (en la carpeta iacl-ejemplo): python medida.py
"""
from mundo.ciudad import Ciudad, preparar_terminal
from busqueda import ProblemaRuta, costo_uniforme

preparar_terminal()
c = Ciudad.cargar()

class RutaConMedida(ProblemaRuta):
    """Cada calle cuesta: peso_min·minutos + peso_cuadras·1 + peso_centro·(1 si es del centro)."""

    def __init__(self, ciudad, origen, destino, peso_min, peso_cuadras, peso_centro):
        super().__init__(ciudad, origen, destino, heuristica="cero")
        self.pesos = (peso_min, peso_cuadras, peso_centro)

    def sucesores(self, estado):
        p_min, p_cuadras, p_centro = self.pesos
        return [(d, s, p_min * k + p_cuadras + p_centro * (k == 3))
                for d, s, k in self.ciudad.sucesores(estado)]

def medir(camino):
    tramos = list(zip(camino, camino[1:]))
    minutos = sum(c.costo(a, b) for a, b in tramos)
    centro = sum(c.costo(a, b) == 3 for a, b in tramos)
    return minutos, len(tramos), centro

MEDIDAS = {"solo rapidez": (1, 0, 0), "solo batería": (0, 1, 0),
           "batería sin riesgo": (0, 1, 10), "equilibrio": (1, 1, 2)}
rutas = {}
for nombre, pesos in MEDIDAS.items():
    r = costo_uniforme(RutaConMedida(c, c.deposito, c.punto("E"), *pesos))
    rutas[nombre] = r.camino
    minutos, cuadras, centro = medir(r.camino)
    print(f"{nombre:<20} {minutos:>3} min  {cuadras:>3} cuadras  {centro:>2} por el centro")

print("\nLa ruta más rápida (#):")
print(c.dibujar(ruta=rutas["solo rapidez"]))
print("\nLa ruta que gasta menos batería (#):")
print(c.dibujar(ruta=rutas["solo batería"]))
```

3. Córrelo con `python medida.py` (en macOS y Linux, `python3 medida.py`).
4. Cambia los pesos de `"equilibrio"` y vuelve a correrlo.
5. Corre la solución que trae el código de ejemplo, `python -m cap01` (en macOS y Linux, `python3 -m cap01`): compara tres medidas (cuadras, minutos y seguridad, que suma 10 por cada calle del centro) para las seis entregas.

Si PowerShell no te deja activar el entorno, corre una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

**Qué observar:** con «solo rapidez» el robot tarda 19 minutos pero recorre 18 cuadras: baja por la avenida del oeste y vuelve por la del sur, donde las calles cuestan 1 minuto. Con «solo batería» recorre 14 cuadras, el mínimo posible, pero tarda 30 minutos porque cruza 5 calles del centro. «Batería sin riesgo» también hace 14 cuadras, sin pisar el centro, en 25 minutos, y «equilibrio» encuentra una ruta de 14 cuadras y 20 minutos que casi no pierde en nada. Son las mismas cifras que el laboratorio de arriba. El robot y el mapa son los mismos en las cuatro corridas: lo único que cambió es la medida de desempeño.

## Lo que la IA clásica resolvió y lo que nunca logró

Con setenta años de distancia se puede hacer un balance honesto.

**Lo que resolvió, y sigue funcionando todos los días:**

- **Buscar rutas y secuencias.** A* y sus parientes (capítulos 3 y 4) calculan las rutas de los navegadores, mueven a los personajes de los videojuegos y guían a los robots de almacén.
- **Jugar juegos de información completa.** La búsqueda adversaria (capítulo 6) venció al campeón mundial de ajedrez en 1997, y en 2007 el programa Chinook demostró que las damas inglesas terminan en empate si los dos juegan perfecto.
- **Asignar recursos con restricciones.** Los resolutores de restricciones (capítulo 7) arman horarios de hospitales, turnos de tripulaciones y la asignación de puertas de embarque en aeropuertos.
- **Razonar con reglas.** Los motores de reglas de negocio (capítulo 10) deciden créditos, precios de seguros y validaciones en sistemas de empresas, y la verificación formal con lógica (capítulo 8 y [Lógica simbólica](https://aaramirez.github.io/logica-simbolica/temario.html)) comprueba circuitos y programas críticos.
- **Planificar.** Los planificadores automáticos (capítulo 13) programaron observaciones de telescopios espaciales y operaciones de sondas de la NASA.

**Lo que nunca logró:**

- **El sentido común.** El proyecto Cyc, iniciado en 1984 por Douglas Lenat, intentó escribir a mano millones de reglas del conocimiento cotidiano («el agua moja», «un objeto soltado cae»). Avanzó mucho y nunca llegó a cubrir lo suficiente. El conocimiento cotidiano resultó inmenso, lleno de excepciones e implícito.
- **La percepción.** Reconocer una cara o entender una frase hablada nunca se pudo escribir en reglas. Es la paradoja que formuló Hans Moravec en los años ochenta: lo que a una persona le cuesta (el ajedrez, el cálculo) resultó fácil para una computadora, y lo que hace sin esfuerzo un niño de dos años (ver, caminar, agarrar) resultó dificilísimo.
- **Aprender sola su conocimiento.** Todo sistema simbólico depende de que alguien escriba el mapa, las reglas o las acciones: es el **cuello de botella de la adquisición de conocimiento** (*knowledge acquisition bottleneck*). El aprendizaje automático nació en buena parte para saltarlo.

Lo que la IA clásica sí dejó es una manera de pensar los problemas: formularlos con precisión, separar el conocimiento del algoritmo que lo usa y pedir garantías (¿encuentra siempre la solución? ¿es la mejor? ¿cuánto cuesta?). Esa manera de pensar es justamente lo que les falta a muchos sistemas modernos, y por eso vuelve, como muestra el capítulo 14.

> **Un caso real.** Los navegadores de calles que llevan los teléfonos son, por dentro, buscadores de rutas sobre un grafo enorme: cada cruce es un nodo y cada tramo de calle una arista con un costo (tiempo estimado según el tráfico). Con millones de nodos, ni siquiera A* alcanza para responder en milisegundos, así que los servicios preprocesan el mapa con técnicas como las jerarquías de contracción (*contraction hierarchies*), publicadas en 2008, que agregan «atajos» precalculados entre cruces importantes. El motor de rutas abierto OSRM, que usa datos de OpenStreetMap, es un ejemplo público de esa técnica. La lección es la del capítulo: la búsqueda clásica no desapareció; se volvió infraestructura.

> **En la práctica.** **La primera reunión.** Inés le explicó al jefe de operaciones que R-1 no va a «tener inteligencia» en abstracto: va a elegir acciones para maximizar una medida de desempeño, y esa medida la tienen que escribir ellos. La pregunta que le devolvió fue concreta: «¿qué es para ti un buen día de R-1?». Salieron tres respuestas que no siempre se llevan bien: todos los paquetes dentro de su ventana horaria, la menor distancia posible (la batería es cara) y ningún riesgo en las avenidas del centro. Acordaron empezar por lo más simple, que R-1 encuentre una ruta entre dos puntos del mapa, y dejar anotado que la medida de desempeño tiene que pesar las tres cosas. Formular ese problema con precisión es el tema del capítulo 2.

## La idea clave

Hay cuatro maneras de definir la inteligencia artificial, según se mire cómo piensa o cómo actúa la máquina y se la compare con las personas o con un ideal de racionalidad. La prueba de Turing mide la conducta humana y sus críticas (ELIZA, la habitación china) muestran que engañar no es entender. La historia del campo, desde Dartmouth en 1956, alterna primaveras de promesas y dos inviernos de decepción, y dos tradiciones, la simbólica y la estadística, que hoy trabajan juntas. El curso adopta el enfoque del **agente racional**: un sistema que percibe y actúa, y que en cada momento **elige la acción que se espera que maximice una medida de desempeño con lo que sabe**. Como esa medida la define el diseñador, cambiarla cambia lo que significa actuar bien.

## Pruébate

### Pruébate

- **¿Qué dos ejes ordenan las cuatro definiciones de IA?**
  Respuesta: Si importa el proceso interno (pensar) o la conducta (actuar), y si se compara con las personas o con un ideal de racionalidad. Sus combinaciones dan pensar como humano, actuar como humano, pensar racionalmente y actuar racionalmente.
- **¿Qué tiene que lograr una máquina para pasar la prueba de Turing?**
  Respuesta: Que un interrogador que conversa por escrito con ella y con una persona, sin verlas, no logre distinguir cuál es la máquina con más acierto que al azar.
- **¿Por qué ELIZA es un argumento contra la prueba de Turing?**
  Respuesta: Porque conseguía que algunas personas creyeran que las comprendía usando solo palabras clave y plantillas, sin ningún modelo de lo que se hablaba: muestra que parecer humano en una conversación corta no exige entender.
- **¿Qué dos causas principales llevaron al primer invierno de la IA?**
  Respuesta: Los programas que funcionaban con problemas pequeños no escalaban por la explosión combinatoria, y les faltaba conocimiento del mundo (como mostró el fracaso de la traducción automática). El informe Lighthill de 1973 llevó a recortar los fondos.
- **Si R-1 elige la mejor ruta según lo que sabe y un accidente la bloquea justo después, ¿actuó de forma irracional?**
  Respuesta: No. Racional significa maximizar el desempeño esperado con la evidencia disponible, no acertar siempre; acertar siempre exigiría conocer el futuro (omnisciencia).
- **¿Por qué cambiar la medida de desempeño cambia la conducta racional del robot?**
  Respuesta: Porque la racionalidad se define respecto de esa medida: si se premia la rapidez, lo racional es la ruta más corta aunque gaste más; si se premia la energía o la seguridad, la mejor acción es otra. El robot y el mapa no cambian; cambia qué significa «mejor».

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la prueba de Turing total y qué capacidades le agrega a la original?
   Pista: busca «total Turing test Harnad».
2. ¿Qué es un CAPTCHA y por qué se lo llama una prueba de Turing invertida?
   Pista: busca «CAPTCHA reverse Turing test von Ahn 2003».
3. ¿Qué fue la conferencia de 1958 «Mechanisation of Thought Processes» en Teddington y qué presentó allí Oliver Selfridge?
   Pista: busca «Pandemonium Selfridge 1958».
4. ¿Qué es el «efecto IA», por el cual lo que ya se resolvió deja de considerarse inteligencia artificial?
   Pista: busca «AI effect Larry Tesler theorem».
5. ¿Cuántos parámetros tenía la red que ganó ImageNet en 2012 y en qué hardware se entrenó?
   Pista: busca «AlexNet 2012 GPU parameters».

## Para saber más

### Para saber más

- [A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence](https://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html) · el texto completo de la propuesta de 1955, en inglés
- [Computing Machinery and Intelligence](https://redirect.cs.umbc.edu/courses/471/papers/turing.pdf) · el artículo de Turing de 1950, en inglés
- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) · el sitio del libro de Russell y Norvig (4.ª ed.), con material y código; los capítulos 1 y 2 tratan este tema, en inglés
- [The Quest for Artificial Intelligence](https://ai.stanford.edu/~nilsson/QAI/qai.pdf) · la historia del campo contada por Nils Nilsson, que trabajó en Shakey y en A*, libro gratuito en inglés
