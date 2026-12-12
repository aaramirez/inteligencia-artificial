# Inteligencia artificial clásica

> Agentes racionales, búsqueda informada y adversaria, restricciones, lógica, razonamiento con incertidumbre, planificación y sistemas expertos: las ideas de la IA simbólica, con laboratorios donde ves a los algoritmos pensar paso a paso.

Autor: Alexander A. Ramírez M.. Licencia: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es). Sitio: https://aaramirez.github.io/inteligencia-artificial/

---

# Tabla de contenido

*Los 14 capítulos con sus secciones y sus laboratorios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/temario.html.

## Parte 1 · Agentes y problemas

Qué significa que una máquina actúe con inteligencia y cómo se convierte una tarea en un problema que se puede resolver.

### 01. Qué es la inteligencia artificial: de Dartmouth al agente racional

Cuatro maneras de definir la IA, sus primaveras e inviernos, y por qué el curso adopta la idea de agente racional.

- Pensar como humano, actuar como humano, pensar racionalmente, actuar racionalmente
- La prueba de Turing y sus críticas
- Dartmouth (1956), el entusiasmo simbólico y los inviernos de la IA
- IA simbólica frente a IA estadística: dos tradiciones que hoy se mezclan
- El agente racional: percepciones, acciones y medida de desempeño
- Lo que la IA clásica resolvió y lo que nunca logró

**Laboratorios**

- Línea de tiempo interactiva de la IA: hitos, primaveras e inviernos, filtrables por enfoque
- Cambia la medida de desempeño del robot de reparto y mira cómo cambia la conducta «racional»

**La idea clave:** Ser inteligente, para una máquina, es elegir la acción que maximiza una medida de desempeño con lo que sabe.

### 02. Agentes, entornos y la formulación de problemas

Tipos de entorno y de agente, y cómo se describe un problema como estados, acciones, metas y costos.

- Propiedades de un entorno: observable, determinista, episódico, estático, discreto, multiagente
- Agentes reactivos, con modelo, basados en metas y basados en utilidad
- Formular un problema: estado inicial, acciones, transiciones, prueba de meta y costo
- El espacio de estados y su tamaño: del 8-*puzzle* al cubo de Rubik
- Abstraer: qué detalles del mundo se dejan fuera
- Descomponer problemas: submetas, grafos Y-O y cuándo conviene dividir

**Laboratorios**

- Clasifica entornos (ajedrez, taxi, póker, robot de reparto) moviendo cada propiedad y mira qué tipo de agente hace falta
- Explorador del espacio de estados: genera los sucesores del robot en la cuadrícula y mira cómo crece el árbol

**La idea clave:** Antes de buscar una solución hay que formular bien el problema: estados, acciones, meta y costo.

## Parte 2 · Buscar

Encontrar soluciones explorando un espacio de estados: a ciegas, con una pista, mejorando de a poco o contra un rival.

### 03. Búsqueda no informada

Anchura, profundidad, costo uniforme y profundización iterativa, comparadas en tiempo, memoria y optimalidad.

- El árbol de búsqueda, la frontera y el conjunto de explorados
- Búsqueda en anchura y en profundidad, vistas como estrategias de un agente (los recorridos en sí están en Algoritmos y estructuras de datos)
- Costo uniforme: cuando los pasos no cuestan lo mismo
- Profundidad limitada y profundización iterativa
- Búsqueda bidireccional
- Completitud, optimalidad, tiempo y memoria: la tabla que las compara a todas

**Laboratorios**

- El robot busca la ruta en la cuadrícula: elige anchura, profundidad o costo uniforme y mira el orden en que se expanden las celdas
- Contador de nodos y memoria: agranda el mapa y compara cuánto aguanta cada estrategia

**La idea clave:** La estrategia de búsqueda es solo el orden en que se saca algo de la frontera.

### 04. Búsqueda informada: A* y heurísticas

Voraz, A* y sus variantes, y cómo se inventa una buena heurística.

- La función de evaluación: costo hecho más costo estimado
- Búsqueda voraz: rápida y miope
- A*: por qué con una heurística admisible encuentra la ruta óptima
- Admisibilidad y consistencia
- Inventar heurísticas: problemas relajados, distancia Manhattan y bases de datos de patrones
- Cuando falta memoria: IDA* y búsqueda con memoria acotada
- Dónde vive A* hoy: navegadores, videojuegos y robots

**Laboratorios**

- A* paso a paso: dibuja paredes en la cuadrícula y mira la frontera y los valores *g*, *h* y *f* de cada celda
- Mueve el peso de la heurística (de 0 a 5) y compara nodos expandidos con la calidad de la ruta
- 8-*puzzle*: compara piezas fuera de lugar contra distancia Manhattan y mira cuántos estados ahorra cada una

**La idea clave:** Una heurística admisible guía la búsqueda sin hacerle perder la solución óptima.

### 05. Búsqueda local y optimización

Cuando importa el estado final y no el camino: ascenso de colinas, recocido simulado, haz local y algoritmos genéticos.

- Problemas donde el camino no importa: las 8 reinas y la ubicación de depósitos
- El paisaje de estados: máximos locales, mesetas y crestas
- Ascenso de colinas y sus reinicios aleatorios
- Recocido simulado: aceptar empeorar para escapar
- Búsqueda de haz local
- Algoritmos genéticos: población, cruce y mutación
- Metaheurísticas en la industria, en una línea (están en Investigación de operaciones)

**Laboratorios**

- Paisaje 3D: suelta escaladores en distintos puntos y mira cuáles quedan atrapados en un máximo local
- Recocido simulado con las 8 reinas: mueve la temperatura y el ritmo de enfriamiento
- Algoritmo genético que ubica los depósitos del robot: cambia la tasa de mutación y mira evolucionar la población

**La idea clave:** Mejorar de a poco funciona, siempre que haya una forma de escapar de los máximos locales.

### 06. Juegos y búsqueda adversaria

Minimax, poda alfa-beta, funciones de evaluación y Monte Carlo en árboles de juego.

- Juegos como búsqueda: jugadores, turnos, estados terminales y utilidad
- Minimax: suponer que el rival juega perfecto
- Poda alfa-beta y la importancia del orden de las jugadas
- Cortar la búsqueda: funciones de evaluación y profundidad limitada
- Juegos con azar: expectiminimax
- Búsqueda de árbol Monte Carlo (MCTS)
- De Deep Blue a AlphaGo: la búsqueda con y sin aprendizaje

**Laboratorios**

- Árbol minimax interactivo: cambia los valores de las hojas y mira subir los valores y encenderse las ramas podadas por alfa-beta
- Juega al gato (tres en raya) contra minimax y elige la profundidad del oponente
- MCTS en vivo: mira crecer el árbol con cada simulación y cómo se concentra en la mejor jugada

**La idea clave:** En un juego se busca la mejor jugada suponiendo que el rival también busca la suya.

### 07. Problemas de satisfacción de restricciones

Variables, dominios y restricciones: vuelta atrás, propagación y heurísticas para resolver horarios, mapas y sudokus.

- Formular un CSP: variables, dominios y restricciones
- Ejemplos: coloreo de mapas, sudoku y turnos de entrega
- Búsqueda con vuelta atrás (*backtracking*)
- Heurísticas: variable más restringida y valor menos restrictivo
- Propagación: verificación hacia adelante y consistencia de arcos (AC-3)
- Búsqueda local para CSP: mínimos conflictos
- La estructura del problema: árboles y descomposición

**Laboratorios**

- Colorea un mapa con vuelta atrás y con AC-3: mira cómo se tachan valores de los dominios en cada paso
- Sudoku con propagación: activa o apaga cada heurística y cuenta los retrocesos
- Asigna franjas de entrega al robot con restricciones de horario y mira qué restricción provoca cada conflicto

**La idea clave:** Propagar restricciones poda el espacio antes de buscar: muchas veces resuelve el problema casi solo.

## Parte 3 · Conocer y razonar

Escribir lo que el agente sabe en un lenguaje formal y deducir lo que no está escrito.

### 08. Agentes basados en conocimiento y lógica proposicional

Una base de conocimiento, el ciclo decir-preguntar y la inferencia en lógica proposicional.

- La base de conocimiento y el ciclo decir-preguntar
- Un mundo con peligros ocultos: el robot que deduce dónde hay calles cerradas
- Lógica proposicional en una línea: sintaxis y modelos (completa en Lógica simbólica)
- Consecuencia lógica y verificación de modelos
- Encadenamiento hacia adelante y hacia atrás con cláusulas de Horn
- Del agente lógico a SAT: por qué importan los resolutores modernos (DPLL y CDCL están en Lógica simbólica)

**Laboratorios**

- El mundo de las calles cerradas: el robot recibe percepciones y la base de conocimiento marca qué celdas son seguras
- Encadenamiento hacia adelante y hacia atrás: mira qué reglas se disparan y en qué orden

**La idea clave:** Un agente lógico no programa cada caso: escribe lo que sabe y deduce el resto.

### 09. Lógica de primer orden para representar conocimiento

Objetos, relaciones y cuantificadores para escribir lo que se sabe del mundo, y cómo se razona con ellos.

- Por qué no alcanza la lógica proposicional: objetos y relaciones
- Ingeniería del conocimiento: elegir el vocabulario de un dominio
- Unificación y encadenamiento en primer orden
- Resolución y Prolog en una línea (completos en Lógica simbólica)
- Eventos, tiempo y cambio: el problema del marco
- Expresividad frente a tratabilidad: el precio de decir más
- Los límites de la lógica: excepciones, sentido común y razonamiento no monótono

**Laboratorios**

- Escribe reglas sobre la ciudad del robot (calles, horarios, paquetes) y pregunta qué se puede deducir
- Unificador visual: dos expresiones y la sustitución que las hace iguales, o el punto donde fallan

**La idea clave:** Elegir bien los objetos y las relaciones del dominio es la mitad del trabajo de representar conocimiento.

### 10. Redes semánticas, marcos y sistemas expertos

Representaciones no lógicas con herencia y valores por defecto, y los sistemas de reglas de los años 80: cómo funcionaban, por qué cayeron y dónde siguen.

- Categorías y herencia: redes semánticas y marcos (*frames*) con valores por defecto
- Ontologías y grafos de conocimiento: lo que quedó de esas ideas
- Comparar formalismos: qué gana y qué pierde cada uno frente a la lógica
- Qué es un sistema experto: base de conocimiento más motor de inferencia
- Reglas de producción, la memoria de trabajo y el ciclo reconocer-actuar
- MYCIN, XCON y los factores de certeza; el cuello de botella de adquirir el conocimiento
- Explicar el razonamiento: el «por qué» y el «cómo»
- Por qué cayeron y dónde siguen: motores de reglas de negocio y sistemas de diagnóstico

**Laboratorios**

- Red semántica de vehículos de reparto: agrega excepciones y mira cómo se heredan o se bloquean las propiedades
- Mini sistema experto que diagnostica por qué el robot no entrega: responde preguntas y pide la explicación de cada conclusión
- Cambia el orden de las reglas y la estrategia de resolución de conflictos y mira cómo cambia la conclusión

**La idea clave:** Un sistema de reglas es transparente: siempre puede explicar por qué concluyó lo que concluyó.

## Parte 4 · Incertidumbre y decisión

Razonar y decidir cuando los sensores fallan y el mundo no es seguro.

### 11. Razonar con incertidumbre: redes bayesianas

Por qué la lógica no alcanza con incertidumbre y cómo una red bayesiana representa creencias y las actualiza.

- Por qué la lógica sola no alcanza: sensores ruidosos y conocimiento incompleto
- Probabilidad y regla de Bayes en una línea (completas en Probabilidad, de Matemática)
- Independencia condicional: la idea que hace manejable el problema
- Redes bayesianas: el grafo, las tablas y lo que significa cada flecha
- Inferencia: de la causa al efecto y del efecto a la causa
- Explicar descartando (*explaining away*)
- Modelos en el tiempo, en una línea: cadenas de Markov y modelos ocultos (el filtro de Kalman está en Robótica)

**Laboratorios**

- Red bayesiana del retraso de una entrega (lluvia, tráfico, avería): fija evidencias y mira cómo se actualizan todas las probabilidades
- Explicar descartando en vivo: observa el retraso, luego la lluvia, y mira cómo baja la sospecha de avería

**La idea clave:** Una red bayesiana representa qué depende de qué y actualiza todas las creencias con cada evidencia.

### 12. Utilidades y decisiones

Utilidad esperada, diagramas de influencia y el valor de la información para decidir con riesgo.

- Preferencias y utilidad: de lo que se prefiere a un número
- Maximizar la utilidad esperada
- Actitud ante el riesgo
- Redes de decisión y diagramas de influencia
- El valor de la información: cuándo vale la pena mirar antes de actuar
- Decisiones en secuencia: los procesos de decisión de Markov en una línea (completos en Aprendizaje por refuerzo)

**Laboratorios**

- Diagrama de influencia: elige la ruta del robot con riesgo de lluvia, mueve probabilidades y utilidades y mira cambiar la decisión
- Calculadora del valor de la información: ¿conviene consultar el pronóstico antes de salir?

**La idea clave:** Decidir bien bajo incertidumbre es maximizar la utilidad esperada, no apostar al mejor caso.

## Parte 5 · Planificar y conectar

Del plan de un día de entregas a los agentes de hoy, donde estas ideas siguen trabajando.

### 13. Planificación automática

Acciones con precondiciones y efectos, planificación hacia adelante y hacia atrás, y planificación jerárquica.

- Qué es planificar: de la búsqueda de rutas a la secuencia de acciones
- STRIPS y PDDL: precondiciones, efectos y metas
- Planificar hacia adelante y hacia atrás, con heurísticas independientes del dominio
- Planificación de orden parcial
- Planificación jerárquica: descomponer tareas en subtareas
- Planificar y actuar en un mundo que cambia: monitoreo y replanificación
- Planificación con tiempo y recursos

**Laboratorios**

- Planifica el día del robot (recoger, cargar, entregar, recargar): escribe acciones en PDDL simplificado y mira el plan que sale
- Mundo de bloques: compara planificación hacia adelante y hacia atrás, nodo por nodo
- Cierra una calle a mitad del plan y mira cómo el robot replanifica

**La idea clave:** Describir las acciones por sus precondiciones y efectos permite que un mismo planificador sirva para cualquier dominio.

### 14. La IA clásica dentro de la IA moderna

Dónde siguen vivas estas ideas: búsqueda en agentes con modelos de lenguaje, planificadores verificados y sistemas neurosimbólicos.

- Del símbolo al dato: qué cambió con el aprendizaje automático (desarrollado en Aprendizaje automático y Aprendizaje profundo)
- La búsqueda que sobrevivió: AlphaGo, AlphaZero y MCTS guiado por redes
- Agentes con modelos de lenguaje: el bucle percibir-pensar-actuar y la búsqueda sobre razonamientos (árbol de pensamientos)
- Planificar con modelos de lenguaje: el modelo propone, el planificador o el verificador comprueba
- Sistemas neurosimbólicos: aprender con redes, razonar con lógica
- Grafos de conocimiento y reglas al lado de los modelos
- Lo que la IA clásica sigue haciendo mejor: garantías, explicaciones y pocos datos

**Laboratorios**

- Árbol de pensamientos: compara una respuesta directa con una búsqueda en anchura sobre pasos de razonamiento y mira qué ramas se descartan
- El modelo propone y el verificador decide: un plan generado se comprueba contra las precondiciones y se marcan los pasos inválidos

**La idea clave:** Los modelos de lenguaje no reemplazaron a la búsqueda ni a la lógica: las usan como herramientas.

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

---

# Juegos y búsqueda adversaria

*Hasta ahora R-1 buscaba rutas en una ciudad que no le llevaba la contraria. Ahora aparece Veloz, el robot de otra empresa, que también quiere el pedido. Este capítulo enseña a buscar la mejor jugada cuando alguien más juega en contra: minimax, la poda alfa-beta, las funciones de evaluación, el azar y la búsqueda de árbol Monte Carlo, de Deep Blue a AlphaGo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/06-juegos.html.

## Juegos como búsqueda: jugadores, turnos, estados terminales y utilidad

La alcaldía de la ciudad de R-1 abrió un programa piloto: los pedidos de la plaza central se asignan al primer robot que llega al punto de retiro. Reparto Ejemplo no es la única empresa en el piloto. **Veloz**, el robot de otra empresa ficticia de reparto, recorre las mismas calles y quiere los mismos pedidos. Inés Calderón, la ingeniera que programa a R-1, se dio cuenta de que el A* del capítulo 4 ya no alcanza: elegir una calle sin pensar en lo que hará Veloz es como jugar ajedrez sin mirar las piezas del rival.

> **Imagínalo así.** Cuando juegas ajedrez, no piensas solo «¿qué jugada me acerca a ganar?». Piensas «si muevo el caballo aquí, ¿qué me contesta el otro? y si me contesta eso, ¿qué hago yo?». Cada jugada tuya abre un abanico de respuestas suyas, y cada respuesta, un abanico de jugadas tuyas. Jugar bien es recorrer ese abanico con la cabeza antes de tocar una pieza.

Ese abanico es un árbol de búsqueda, como los de los capítulos 3 y 4, con una diferencia: los niveles se alternan entre dos jugadores con intereses opuestos. Cada nivel es una **capa** (*ply*), la jugada de uno solo de los dos: una jugada completa de ajedrez son dos capas. A eso se le llama **búsqueda adversaria** (*adversarial search*). Para formular un juego hacen falta seis piezas, casi las mismas que para un problema de búsqueda:

- El **estado inicial** (*initial state*): el tablero vacío del gato, o la posición de los dos robots al aparecer el pedido.
- **Jugador** (*player*): de quién es el turno en cada estado.
- **Acciones** (*actions*): las jugadas legales en ese estado.
- **Resultado** (*result*): el estado que deja una jugada, el modelo de transición.
- **Prueba de terminal** (*terminal test*): si la partida terminó. Los estados donde termina son los **estados terminales** (*terminal states*).
- **Utilidad** (*utility*): un número para cada estado terminal, desde el punto de vista de un jugador. En el gato, +1 si gana X, −1 si gana O y 0 si empatan.

Al jugador que quiere el número más alto se le llama MAX; al rival, que quiere el más bajo, MIN. Los juegos de este capítulo son de **suma cero** (*zero-sum*): lo que gana uno lo pierde el otro, así que basta un solo número de utilidad. También son de **información perfecta** (*perfect information*): los dos ven todo el tablero, como en el ajedrez y a diferencia del póker.

El gato (tres en raya, *tic-tac-toe*) es el banco de pruebas de Inés porque su árbol completo cabe en memoria. Desde el tablero vacío hay 255.168 partidas posibles y 5.478 posiciones distintas que pueden aparecer en una partida. El ajedrez, en cambio, tiene unas 35 jugadas legales por posición y partidas de unas 80 jugadas por bando, y Claude Shannon estimó en 1950 que su árbol tiene del orden de 10¹²⁰ partidas. Nadie puede recorrerlo entero: por eso este capítulo existe.

## Minimax: suponer que el rival juega perfecto

Si el rival fuera un muro, R-1 elegiría la hoja con el número más alto y listo. Pero Veloz no va a dejarle esa hoja: en su turno elegirá la que más le convenga a él, es decir, la de menor utilidad para R-1. La respuesta clásica es suponer lo peor razonable: que el rival juega perfecto. Esa suposición da el **valor minimax** (*minimax value*) de cada estado:

- En un estado terminal, su utilidad.
- En un estado donde juega MAX, el **máximo** de los valores minimax de sus hijos.
- En un estado donde juega MIN, el **mínimo** de los valores minimax de sus hijos.

El **algoritmo minimax** (*minimax algorithm*) calcula esos valores con una búsqueda en profundidad: baja hasta las hojas, y al volver sube los valores alternando máximos y mínimos. La jugada que conviene en la raíz es la del hijo con el valor más alto. La idea viene de la teoría de juegos de John von Neumann, que en 1928 demostró el teorema minimax para juegos de suma cero.

```
función valor_max(estado):
    si es_terminal(estado): devolver utilidad(estado)
    v = −∞
    para cada acción en acciones(estado):
        v = max(v, valor_min(resultado(estado, acción)))
    devolver v

función valor_min(estado):                 # igual, con min y +∞
    si es_terminal(estado): devolver utilidad(estado)
    v = +∞
    para cada acción en acciones(estado):
        v = min(v, valor_max(resultado(estado, acción)))
    devolver v
```

*Diagrama: **Minimax sube los valores.** El pedido de la plaza como árbol de dos capas. En la raíz juega R-1 (MAX, triángulo hacia arriba) y elige una de tres calles; contesta Veloz (MIN, triángulo hacia abajo) con una de las suyas; en las nueve hojas, la utilidad para R-1 en minutos de ventaja al llegar. Cada nodo de Veloz (MIN) toma el menor de sus tres hijos: 4, 2 y 1. La raíz (R-1, MAX) toma el mayor de esos tres: 4. Las flechas gruesas marcan la **variante principal** (*principal variation*), la partida que ocurre si los dos juegan perfecto: R-1 va por la calle norte, Veloz contesta con su mejor respuesta y R-1 llega 4 minutos antes. La calle sur tiene una hoja de 8, pero no sirve si el rival puede contestar con un 1.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/06-juegos.html#06-diagrama-1))

Fíjate en lo que dice la figura: la calle del centro tiene una hoja que vale 7 y la del sur una que vale 8, mucho más que el 4 que garantiza la calle norte. Un agente ingenuo, que mirara solo la mejor hoja de cada calle, podría ir por ellas. Minimax no, porque Veloz no va a elegir esas hojas por cortesía. Y si el rival juega mal, a R-1 le irá todavía mejor que el valor minimax: ese número es un piso garantizado.

Minimax es **completo** si el árbol es finito y **óptimo** contra un rival óptimo. Su costo es el de una búsqueda en profundidad completa: tiempo $O(b^m)$, con $b$ jugadas legales por posición y $m$ capas de profundidad, y memoria $O(bm)$. En el gato, minimax recorre desde el tablero vacío 549.946 nodos y concluye que el valor es 0: si los dos juegan bien, siempre empatan. En ajedrez, $35^{80}$ es un número sin sentido físico.

Con más de dos jugadores la idea se generaliza: cada nodo guarda un vector de utilidades, una por jugador, y en su turno cada uno maximiza la suya. Aparecen alianzas que se forman y se rompen, y el análisis se complica; aquí basta con dos.

## Poda alfa-beta y la importancia del orden de las jugadas

Mira de nuevo la figura anterior. Cuando minimax ya sabe que la calle norte garantiza 4, empieza la calle del centro y su primera hoja vale 2. En ese momento ya puede dejar de mirar esa calle: Veloz tiene ahí una respuesta que deja a R-1 en 2 o menos, y R-1 ya tiene 4 asegurado por otro lado. Las otras dos hojas del centro, sean lo que sean, no cambian la decisión. Saltárselas es la **poda alfa-beta** (*alpha-beta pruning*).

> **Imagínalo así.** Estás eligiendo restaurante con un amigo que siempre escoge el plato más barato del menú para ti. Ya viste un restaurante donde lo peor que te puede tocar es un plato de 12. Abres el menú del segundo y el primer plato cuesta 5. No necesitas leer el resto de ese menú: tu amigo te dará 5 o algo peor, y ya tienes 12 asegurado en el otro.

El algoritmo lleva dos números mientras baja por el árbol:

- **α** (alfa): el mejor valor que MAX ya tiene garantizado en algún punto del camino desde la raíz. Empieza en −∞ y solo sube.
- **β** (beta): el mejor valor (el más bajo) que MIN ya tiene garantizado en el camino. Empieza en +∞ y solo baja.

Cuando en algún nodo α ≥ β, los hermanos que faltan no pueden influir en la decisión de la raíz y se podan. El resultado es exactamente el mismo valor que daría minimax: la poda nunca cambia la respuesta, solo ahorra trabajo. Donald Knuth y Ronald Moore publicaron en 1975 el análisis que la hizo famosa, aunque la idea circulaba desde finales de los años 50 entre los primeros programas de ajedrez.

*Diagrama: **Alfa-beta poda tres hojas.** El mismo árbol, con la ventana [α, β] anotada junto a cada nodo de Veloz. La calle norte se recorre entera y deja α = 4 en la raíz. En la calle del centro, la primera hoja vale 2: como 2 ≤ α, el nodo ya no puede valer más de 2 y sus otras dos hojas se podan (en gris, tachadas). En la calle sur, la primera hoja vale 8 (no alcanza para podar), pero la segunda vale 1 y poda la tercera. El valor de la raíz sigue siendo 4, con 6 hojas evaluadas en lugar de 9.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/06-juegos.html#06-diagrama-2))

Cuánto se poda depende del **orden de las jugadas** (*move ordering*). Si en cada nodo se mira primero la mejor jugada, la poda es máxima y alfa-beta examina unos $O(b^{m/2})$ nodos en lugar de $O(b^m)$: con el mismo tiempo, mira el doble de profundo. Con un orden al azar, el número esperado baja a unos $O(b^{3m/4})$. En el peor orden no poda nada. En el gato, recorriendo las casillas en orden fijo, de la 1 a la 9, alfa-beta visita 18.297 nodos desde el tablero vacío, contra los 549.946 de minimax: 30 veces menos. Si prueba primero el centro, después las esquinas y al final los bordes, visita solo 7.275: 75 veces menos.

Los programas reales ordenan las jugadas con heurísticas baratas: primero las capturas, después las jugadas que fueron buenas en búsquedas anteriores. Dos técnicas ayudan mucho:

- La **profundización iterativa** (*iterative deepening*) del capítulo 3: buscar a profundidad 1, después 2, después 3, y usar el mejor orden de cada vuelta para la siguiente. Además, si se acaba el tiempo, siempre hay una jugada lista.
- La **tabla de transposiciones** (*transposition table*): una tabla hash que guarda el valor de las posiciones ya analizadas, porque en ajedrez se llega a la misma posición por órdenes distintos de jugadas.

> **Laboratorio interactivo: Árbol minimax interactivo: cambia los valores de las hojas y mira subir los valores y encenderse las ramas podadas por alfa-beta**
>
> Toca una hoja para subir su valor (o usa el deslizador de la hoja elegida) y mira cómo cambian los valores de los nodos MIN y de la raíz. Activa «Poda alfa-beta» para ver qué hojas no hace falta mirar. Después prueba «Mejor orden» y «Peor orden», que reordenan las ramas sin cambiar el valor de la raíz: ¿cuántas hojas evalúa alfa-beta en cada caso? Cambia la forma del árbol a cuatro capas para ver la poda en más niveles.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/06-juegos.html#06-lab-1

## Cortar la búsqueda: funciones de evaluación y profundidad limitada

Incluso con la mejor poda, un árbol de ajedrez de 80 capas no se recorre. La solución que propuso Shannon en 1950 es cortar la búsqueda a una profundidad fija y, en las posiciones donde se corta, reemplazar la utilidad verdadera, que no se conoce, por una estimación. Esa estimación es la **función de evaluación** (*evaluation function*): un número que dice qué tan buena parece una posición para MAX. La prueba de terminal se reemplaza por una **prueba de corte** (*cutoff test*), que dice dónde parar, normalmente al llegar a cierta profundidad.

La función de evaluación es al juego lo que la heurística fue al A* del capítulo 4: conocimiento del dominio en forma de número. La más común es una **suma ponderada de rasgos** (*weighted linear function*):

$$
\text{Eval}(s) = w_1 f_1(s) + w_2 f_2(s) + \dots + w_n f_n(s)
$$

En ajedrez, el rasgo más famoso es el material, con los valores que aprende todo principiante: peón 1, caballo 3, alfil 3, torre 5, dama 9. Otros rasgos miden la seguridad del rey, la movilidad o la estructura de peones. En el gato, Inés usa una muy simple: el número de líneas (filas, columnas y diagonales) que X todavía puede completar menos las que puede completar O, dividido entre 10 para que nunca llegue a valer lo mismo que ganar (+1) o perder (−1).

Cortar tiene dos peligros conocidos:

- **Posiciones agitadas.** Si se corta justo en medio de un cambio de piezas, la evaluación ve una dama de más que se pierde en la jugada siguiente. Los programas siguen buscando solo las capturas hasta llegar a una posición **quieta** (*quiescent*); eso se llama **búsqueda de quiescencia** (*quiescence search*).
- **El efecto horizonte** (*horizon effect*). Un desastre inevitable que el programa empuja más allá de la profundidad de corte, haciendo jugadas que lo demoran sin evitarlo. Como no lo ve, cree que lo evitó.

*Diagrama: **Minimax con corte, paso a paso.** El flujo de una búsqueda con profundidad limitada: si la posición es terminal, se devuelve su utilidad; si se alcanzó la profundidad de corte, se devuelve la función de evaluación (ámbar); si no, se generan las jugadas, se ordenan (las capturas y la mejor de la vuelta anterior primero) y se busca cada una con alfa-beta. La profundización iterativa envuelve todo: repite la búsqueda con profundidad 1, 2, 3… hasta que se acaba el tiempo y juega la mejor jugada de la última vuelta completa.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/06-juegos.html#06-diagrama-3))

En el laboratorio siguiente juegas contra minimax con alfa-beta y eliges hasta qué profundidad mira. Con 9 capas ve el gato completo y no pierde nunca. Con 1 o 2 capas depende de la función de evaluación de Inés y comete errores que una persona atenta aprovecha: con una sola capa ni siquiera ve que vas a completar una línea.

> **Laboratorio interactivo: Juega al gato (tres en raya) contra minimax y elige la profundidad del oponente**
>
> Juegas con X y empiezas tú (o pulsa «Que empiece la máquina»). Con profundidad 1, prueba a armar una doble amenaza: dos líneas que se completan con una ficha cada una. Sube a 2, a 4 y a 9 y mira, en la lectura de abajo, cuántos nodos examina la máquina en cada jugada y qué valor cree que tiene la posición. ¿Desde qué profundidad ya no logras ganarle?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/06-juegos.html#06-lab-2

### Práctica (en la terminal): Juega al gato contra minimax y cuenta los nodos

Vas a usar el proyecto de ejemplo del curso, `iacl-ejemplo`, para jugar al gato en la terminal contra minimax y comparar cuántos nodos recorre con y sin poda. Si ya lo tienes del [capítulo 1](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html), entra a la carpeta `iacl-ejemplo` y activa su entorno virtual; si no, estos comandos lo descargan, lo descomprimen y crean el entorno (necesitas Python 3.11 o más nuevo; el proyecto solo usa la biblioteca estándar):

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

1. Corre la práctica del capítulo, que cuenta los nodos de cada algoritmo en el árbol completo del gato y juega partidas automáticas entre R-1 y Veloz:

```
# Windows
python -m cap06

# macOS y Linux
python3 -m cap06
```

2. Juega contra Veloz, primero con profundidad 2 y después con búsqueda completa. Escribe el número de casilla, del 1 al 9, de izquierda a derecha y de arriba abajo:

```
# Windows
python -m cap06 --jugar --profundidad 2
python -m cap06 --jugar

# macOS y Linux
python3 -m cap06 --jugar --profundidad 2
python3 -m cap06 --jugar
```

**Qué observar:** la primera tabla da 549 946 nodos para minimax, 18 297 para alfa-beta con las casillas en orden y 7 275 si prueba primero el centro, siempre con el mismo valor 0: con juego perfecto, el gato es empate (el programa separa los miles con un espacio). En las partidas automáticas, si R-1 mira una sola jugada y Veloz busca completo, gana Veloz. Contra Veloz con búsqueda completa no puedes ganar; con profundidad 2, una doble amenaza lo derrota.

## Juegos con azar: expectiminimax

En el backgammon se tiran dos dados antes de cada jugada, y las jugadas posibles dependen de lo que salió. En la ciudad de R-1 pasa algo parecido: un semáforo puede estar en verde o en rojo, y eso cambia qué calle conviene. Minimax no tiene cómo representarlo, porque el semáforo no es un rival que elija lo peor: es azar, con probabilidades.

La solución es agregar al árbol un tercer tipo de nodo, el **nodo de azar** (*chance node*), cuyas ramas son los resultados posibles con su probabilidad. El valor de un nodo de azar es el **valor esperado** (*expected value*) de sus hijos: la suma de cada valor por su probabilidad. Con eso, el algoritmo se llama **expectiminimax** (*expectiminimax*), y lo describió Donald Michie en 1966:

- En un nodo MAX, el máximo de los hijos.
- En un nodo MIN, el mínimo de los hijos.
- En un nodo de azar, $\sum_r P(r) \cdot \text{valor}(\text{hijo}_r)$.

*Diagrama: **Expectiminimax con un semáforo.** R-1 (MAX) elige entre la avenida y la calle lateral. En cada una hay un semáforo (círculo, nodo de azar) que está en verde con probabilidad 0,7 y en rojo con 0,3. Después contesta Veloz (MIN). Por la avenida, los valores de Veloz son 5 (verde) y 1 (rojo), y el valor esperado es 0,7 · 5 + 0,3 · 1 = 3,8; por la lateral, 4 y 3, con valor esperado 3,7. Expectiminimax elige la avenida por poco. Un minimax que tratara al semáforo como rival elegiría la lateral, que tiene el mejor peor caso (3 contra 1).* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/06-juegos.html#06-diagrama-4))

La figura muestra algo que no pasa en minimax. Con minimax, solo importa el orden de las hojas: si se cambian sus valores por otros que conserven el orden (por ejemplo, elevando al cubo números positivos), la jugada elegida es la misma. Con nodos de azar ya no: el valor esperado depende de cuánto valen las hojas, no solo de cuál es mayor. Por eso, en juegos con azar, la función de evaluación debe ser proporcional a la probabilidad de ganar o a la utilidad esperada, no solo ordenar bien las posiciones.

El costo también crece. Si cada tirada tiene $n$ resultados distintos, el tiempo pasa a $O(b^m n^m)$. En backgammon hay 21 tiradas distintas de dos dados, y buscar más allá de unas pocas capas es carísimo. Por eso el gran programa de backgammon de los años 90, TD-Gammon, de Gerald Tesauro, buscaba poco y confiaba en una función de evaluación aprendida por refuerzo; esa historia se cuenta en [Aprendizaje por refuerzo](https://aaramirez.github.io/aprendizaje-por-refuerzo/06-diferencias-temporales.html).

## Búsqueda de árbol Monte Carlo (MCTS)

En el go, el tablero de 19 × 19 tiene unas 250 jugadas legales por posición y las partidas duran unas 150 jugadas. Alfa-beta se ahoga, y peor aún: nadie lograba escribir una buena función de evaluación, porque en el go el valor de una piedra depende de toda la forma que la rodea. Hacía falta otra manera de estimar qué tan buena es una posición. La respuesta fue jugar.

> **Imagínalo así.** Quieres saber si conviene abrir un local en una esquina, y no tienes un modelo económico. Haces otra cosa: imaginas cien días posibles del local, cada uno con clientes al azar, y cuentas en cuántos ganaste dinero. Las simulaciones son toscas, pero si en 80 de 100 ganas y en otra esquina solo en 40, ya sabes bastante. Y si una esquina promete, le dedicas más simulaciones para estar más seguro.

La **búsqueda de árbol Monte Carlo** (*Monte Carlo tree search*, MCTS) estima el valor de una posición con el porcentaje de victorias de muchas partidas simuladas desde ella, llamadas **simulaciones** o ***rollouts*** (partidas de prueba), jugadas al azar o con una política rápida hasta el final. Rémi Coulom le dio el nombre en 2006, y ese mismo año Levente Kocsis y Csaba Szepesvári publicaron UCT, la regla de selección que se usa hoy. MCTS construye un árbol asimétrico que crece hacia las jugadas prometedoras repitiendo cuatro fases:

1. **Selección** (*selection*): desde la raíz, bajar eligiendo en cada nodo un hijo con una regla que equilibra lo que ya rindió y lo poco explorado.
2. **Expansión** (*expansion*): al llegar a un nodo con jugadas sin probar, agregar un hijo nuevo.
3. **Simulación** (*simulation*): desde ese hijo, jugar una partida rápida hasta el final.
4. **Retropropagación** (*backpropagation*): subir el resultado por el camino recorrido, sumando una visita y, si se ganó, una victoria a cada nodo.

*Diagrama: **Las cuatro fases de MCTS.** Cuatro copias del mismo árbol, de izquierda a derecha. En la selección, el camino resaltado baja por los hijos con mayor valor UCB1. En la expansión aparece un nodo nuevo (ámbar). En la simulación, una línea en zigzag llega hasta un final de partida con un resultado (ganó). En la retropropagación, cada nodo del camino suma una visita y una victoria: las fracciones como 3/4 pasan a 4/5. Abajo, la fórmula UCB1 con sus dos términos: el que explota (tasa de victorias) y el que explora (crece para los hijos poco visitados).* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/06-juegos.html#06-diagrama-5))

La regla de selección de UCT aplica a cada nodo del árbol la fórmula UCB1 del problema del bandido multibrazo (Auer, Cesa-Bianchi y Fischer, 2002): se elige el hijo $i$ que maximiza

$$
\text{UCB1}(i) = \frac{w_i}{n_i} + c\sqrt{\frac{\ln N}{n_i}}
$$

donde $w_i$ son las victorias del hijo, $n_i$ sus visitas, $N$ las visitas del padre y $c$ una constante de exploración, muchas veces $\sqrt{2}$. El primer término premia lo que ya funcionó; el segundo crece para los hijos que casi no se visitaron, para que ninguno quede descartado por mala suerte. El dilema de explorar o explotar se cuenta a fondo en [Aprendizaje por refuerzo](https://aaramirez.github.io/aprendizaje-por-refuerzo/01-aprender-por-recompensa.html).

MCTS tiene tres virtudes que explican su éxito. No necesita función de evaluación: le basta con saber jugar al azar y reconocer el final. Es un **algoritmo en cualquier momento** (*anytime algorithm*): se puede detener cuando se quiera y devolver la jugada más visitada hasta ahí. Y su árbol se concentra solo: las ramas malas reciben pocas visitas y las buenas, muchas. Su debilidad es la contraria a la de alfa-beta: una trampa estrecha, una sola jugada del rival que gana, puede pasar inadvertida si las simulaciones al azar casi nunca la encuentran.

> **Laboratorio interactivo: MCTS en vivo: mira crecer el árbol con cada simulación y cómo se concentra en la mejor jugada**
>
> La posición del gato tiene una sola jugada que no pierde. Pulsa «+1 simulación» varias veces para ver las cuatro fases una por una, y después «+100» para ver cómo las visitas se concentran. Mueve la constante de exploración *c*: con 0 el árbol se obsesiona con lo primero que le funcionó; con 3 reparte las visitas casi por igual. ¿Cuántas simulaciones hacen falta para que la jugada correcta sea la más visitada?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/06-juegos.html#06-lab-3

### Práctica (en la terminal): Juega contra Veloz con MCTS

Con el proyecto `iacl-ejemplo` de la práctica anterior, vas a mirar cómo reparte MCTS sus simulaciones y a jugar contra un Veloz que piensa con MCTS en lugar de alfa-beta.

1. En la salida de `python -m cap06` (práctica anterior), busca la última tabla: las visitas de cada casilla con 100, 1.000 y 10.000 simulaciones desde el tablero vacío.
2. Juega contra Veloz con 30 simulaciones por jugada y después con 3.000. Después de cada jugada, Veloz muestra cuántas visitas recibió cada casilla:

```
# Windows
python -m juegos --mcts 30
python -m juegos --mcts 3000

# macOS y Linux
python3 -m juegos --mcts 30
python3 -m juegos --mcts 3000
```

**Qué observar:** con 100 simulaciones desde el tablero vacío, las visitas están casi parejas y MCTS elige una esquina; con 1.000 ya prefiere el centro, y con 10.000 el centro se lleva más de la mitad de las visitas (5 153). Con 30 simulaciones por jugada, Veloz no alcanza a ver tus amenazas y se le puede ganar; con 3.000 es muy difícil. MCTS no sabe nada del gato salvo sus reglas: la calidad sale solo de la cantidad de simulaciones.

## De Deep Blue a AlphaGo: la búsqueda con y sin aprendizaje

En mayo de 1997, en Nueva York, la computadora **Deep Blue** de IBM le ganó a Garry Kasparov, campeón mundial de ajedrez, un encuentro de seis partidas por 3½ a 2½. Un año antes, Kasparov había ganado el primer encuentro por 4 a 2. Deep Blue era la idea de este capítulo llevada al extremo: alfa-beta con extensiones de búsqueda, una función de evaluación escrita a mano con miles de rasgos ajustados por expertos, libros de aperturas, bases de datos de finales y hardware construido a medida, capaz de evaluar unos 200 millones de posiciones por segundo.

En el go, eso no funcionó. Durante años, los mejores programas, ya basados en MCTS desde 2006, jugaban al nivel de un aficionado fuerte. En marzo de 2016, en Seúl, **AlphaGo**, de DeepMind, le ganó 4 a 1 a Lee Sedol, uno de los mejores jugadores del mundo. AlphaGo combinaba MCTS con dos redes neuronales: una **red de política** (*policy network*) que sugería qué jugadas probar, para que la selección no perdiera tiempo en las malas, y una **red de valor** (*value network*) que estimaba quién iba ganando, para no depender solo de simulaciones al azar. Las redes se entrenaron primero con partidas humanas y después jugando contra sí mismas. En 2017, AlphaZero hizo lo mismo sin partidas humanas y aprendió ajedrez, go y shogi.

*Diagrama: **Dos maneras de jugar bien.** A la izquierda, Deep Blue (1997): búsqueda alfa-beta muy profunda y muy ancha (unos 200 millones de posiciones por segundo) guiada por una función de evaluación escrita por expertos. A la derecha, AlphaGo (2016): MCTS mucho más selectiva, que mira muchas menos posiciones, guiada por dos redes que aprendieron qué jugadas probar y quién va ganando. Abajo, lo que comparten: un árbol de jugadas, un rival que se supone perfecto y una estimación del valor en las hojas. Lo que cambia es de dónde sale esa estimación: escrita a mano o aprendida.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/06-juegos.html#06-diagrama-6))

La lección no es que el aprendizaje haya reemplazado a la búsqueda: AlphaGo sin búsqueda jugaba mucho peor que con ella. Lo que cambió fue de dónde salen el orden de las jugadas y la evaluación de las hojas. Hoy conviven las dos escuelas. Stockfish, el motor de ajedrez libre más fuerte, sigue usando alfa-beta, y desde 2020 evalúa las hojas con una red neuronal pequeña y eficiente llamada NNUE. Leela Chess Zero, en cambio, sigue el camino de AlphaZero, con MCTS y una red grande. Un caso extremo es el de las damas: en 2007, el equipo de Jonathan Schaeffer demostró con el programa Chinook que, con juego perfecto de los dos lados, una partida de damas termina en empate. El juego quedó **resuelto** (*solved*).

Más allá de los tableros, la búsqueda adversaria vive en los videojuegos (rivales que planifican con MCTS), en la seguridad (modelar a un atacante que elige su mejor jugada) y en cualquier problema donde haya alguien del otro lado. Cómo siguió la historia de AlphaGo y del MCTS guiado por redes, y su uso en los agentes con modelos de lenguaje, es el tema del [capítulo 14](https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html).

> **Un caso real.** En los torneos de computadoras de ajedrez, los motores se enfrentan sin intervención humana y cada uno publica cómo busca. Stockfish, de código abierto, es el ejemplo más documentado: su búsqueda es alfa-beta con profundización iterativa, tablas de transposiciones, ordenamiento de jugadas y búsqueda de quiescencia, las mismas piezas de este capítulo, refinadas durante años por cientos de colaboradores que prueban cada cambio en millones de partidas automáticas. Su repositorio permite leer la función de búsqueda completa. Es el mejor lugar para ver que las ideas de Shannon de 1950 siguen ganando partidas.

> **En la práctica.** **El pedido de la plaza.** Inés no le puso a R-1 un minimax de ajedrez: la ciudad no se juega por turnos. Pero sí tomó la idea central. Para cada pedido disputado, R-1 arma un árbol pequeño de dos o tres capas con las calles que puede tomar él y las que puede tomar Veloz, y evalúa las hojas con la diferencia de tiempos de llegada que calcula A*. Si en el peor caso Veloz llega antes, R-1 ni lo intenta y se va por otro pedido. Con eso dejó de hacer viajes en vano. Para los semáforos usó nodos de azar con las probabilidades medidas en una semana de recorridos, y aprendió lo que dice la figura del semáforo: el mejor peor caso no siempre es la mejor apuesta.

## La idea clave

En un juego, el árbol de búsqueda alterna los turnos de dos jugadores. Minimax sube los valores de las hojas tomando máximos en los turnos propios y mínimos en los del rival, y así encuentra la jugada que garantiza el mejor resultado contra un rival perfecto. La poda alfa-beta da la misma respuesta mirando muchas menos hojas, sobre todo si las jugadas se ordenan bien. Como ningún árbol interesante se recorre entero, se corta a cierta profundidad y se estima el valor con una función de evaluación. Con azar, los nodos de azar promedian. MCTS reemplaza la evaluación por simulaciones y deja que el árbol crezca hacia lo prometedor. Deep Blue y AlphaGo son la misma idea con dos fuentes de evaluación distintas. En un juego se busca la mejor jugada suponiendo que el rival también busca la suya.

## Pruébate

### Pruébate

- **En un nodo MIN con hijos de valores 6, 3 y 9, ¿qué valor tiene el nodo? ¿Y si es un nodo MAX?**
  Respuesta: Como nodo MIN vale 3, el menor; como nodo MAX vale 9, el mayor.
- **¿Por qué la poda alfa-beta nunca cambia la jugada que elige minimax?**
  Respuesta: Porque solo poda ramas que ya se sabe que no pueden influir en el valor de la raíz: cuando α ≥ β, el jugador de más arriba nunca elegiría llegar a ese nodo.
- **Con el orden perfecto de jugadas, ¿cuántos nodos examina alfa-beta aproximadamente, y qué significa eso en profundidad?**
  Respuesta: Unos O(b^(m/2)) en lugar de O(b^m): con el mismo tiempo puede buscar el doble de profundo.
- **¿Qué es el efecto horizonte?**
  Respuesta: Un problema de cortar la búsqueda a profundidad fija: el programa empuja un desastre inevitable más allá de la profundidad que mira, con jugadas que lo demoran, y cree que lo evitó.
- **Un nodo de azar tiene dos hijos con valores 10 y 2, con probabilidades 0,25 y 0,75. ¿Cuánto vale?**
  Respuesta: 0,25 · 10 + 0,75 · 2 = 2,5 + 1,5 = 4.
- **¿Cuáles son las cuatro fases de MCTS?**
  Respuesta: Selección (bajar por el árbol con UCB1), expansión (agregar un nodo nuevo), simulación (jugar una partida rápida hasta el final) y retropropagación (subir el resultado sumando visitas y victorias).

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un equilibrio de Nash y qué relación tiene con el valor minimax en un juego de suma cero?
   Pista: busca «teorema minimax von Neumann equilibrio de Nash suma cero».
2. ¿Cómo funcionan los programas de póker como Libratus o Pluribus, si en el póker no se ven las cartas del rival?
   Pista: busca «counterfactual regret minimization poker Libratus».
3. ¿Qué es la búsqueda de ventana nula (*principal variation search*) y por qué acelera a alfa-beta?
   Pista: busca «principal variation search null window».
4. ¿Qué es el hashing de Zobrist y por qué se usa en las tablas de transposiciones?
   Pista: busca «Zobrist hashing chess».
5. ¿Qué es PUCT, la variante de UCB que usan AlphaZero y Leela Chess Zero?
   Pista: busca «PUCT AlphaZero selection formula».

## Para saber más

### Para saber más

- [Deep Blue](https://www.ibm.com/history/deep-blue) · la historia de Deep Blue contada por IBM, en inglés
- [Mastering the game of Go with deep neural networks and tree search](https://www.nature.com/articles/nature16961) · el artículo de AlphaGo en Nature (2016), en inglés
- [Stockfish](https://github.com/official-stockfish/Stockfish) · el código del motor de ajedrez libre, con su búsqueda alfa-beta y su evaluación NNUE, en inglés
- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) · el libro de referencia de Russell y Norvig, con el capítulo de búsqueda adversaria y código, en inglés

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

---

# Agentes basados en conocimiento y lógica proposicional

*Un día cae el sistema de la alcaldía y R-1 sale sin la lista de obras. No ve los cruces en obra, solo siente una vibración cuando tiene uno cerca. Este capítulo enseña a escribir lo que el robot sabe en lógica proposicional, a preguntarle qué es seguro y a deducirlo con verificación de modelos y encadenamiento, la base de los resolutores SAT que hoy verifican chips y resuelven dependencias de software.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/08-agentes-logicos.html.

## La base de conocimiento y el ciclo decir-preguntar

Todos los agentes de los capítulos anteriores tenían el conocimiento escondido dentro del algoritmo. A* sabía de la ciudad porque alguien le dio el mapa y una heurística; el CSP de las franjas sabía de horarios porque alguien escribió sus restricciones en código. Si mañana cambia una regla, alguien tiene que reprogramar. Inés Calderón quería algo distinto para R-1: un robot al que se le pueda **decir** algo nuevo, «los cruces en obra hacen vibrar el suelo de los cruces vecinos», y que lo use solo, sin que nadie toque el programa.

> **Imagínalo así.** Piensa en un detective. No tiene una lista de reglas del tipo «si la ventana está rota, el culpable es el jardinero». Tiene una libreta donde anota hechos y reglas generales, y un método para sacar conclusiones de ellas. Si aparece una pista nueva, la anota y vuelve a razonar. El método no cambia; lo que crece es la libreta.

Esa libreta es la **base de conocimiento** (*knowledge base*, KB): un conjunto de **oraciones** (*sentences*), cada una escrita en un **lenguaje de representación del conocimiento** (*knowledge representation language*), que afirman algo sobre el mundo. Un **agente basado en conocimiento** (*knowledge-based agent*) tiene dos operaciones sobre su base:

- **Decir** (*Tell*): agregar una oración. Al principio, el conocimiento de fondo («en el depósito no hay obra»); después, lo que percibe en cada paso.
- **Preguntar** (*Ask*): consultar si algo se deduce de la base. La respuesta no tiene que estar escrita: tiene que **seguirse** de lo escrito.

Lo que hay entre las dos es la **inferencia** (*inference*): el procedimiento que obtiene oraciones nuevas a partir de las que ya están. El programa del agente queda corto y general:

```
función agente_basado_en_conocimiento(percepción):
    decir(KB, «en el paso t percibí percepción»)
    acción = preguntar(KB, «¿qué acción conviene en el paso t?»)
    decir(KB, «en el paso t hice acción»)
    t = t + 1
    devolver acción
```

*Diagrama: **El ciclo decir-preguntar de R-1.** Tres participantes: los sensores, la base de conocimiento y el motor de inferencia. ① Los sensores perciben (por ejemplo, «no hay vibración en el cruce (0, 0)») y el agente se lo **dice** a la base. ② El agente **pregunta** «¿el cruce (0, 1) es seguro?». ③ El motor de inferencia revisa la base y responde «sí, se deduce». ④ El agente actúa: avanza a (0, 1) y le **dice** a la base qué hizo. El ciclo se repite en cada paso; lo único que crece es la base.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/08-agentes-logicos.html#08-diagrama-1))

A esta manera de construir agentes se le llama **enfoque declarativo** (*declarative approach*): se declara qué es verdad y se deja que la inferencia decida qué hacer, en lugar de programar el comportamiento caso por caso, que es el **enfoque procedimental** (*procedural approach*). En la práctica, los sistemas reales mezclan los dos. Pero la ventaja del declarativo es enorme cuando el conocimiento cambia: basta con decirle a la base la regla nueva.

## Un mundo con peligros ocultos: el robot que deduce dónde hay calles cerradas

El día en que cayó el sistema de la alcaldía, R-1 tuvo que salir sin la lista de obras. Inés armó una variante del mapa canónico para estudiar el caso: la esquina noroeste de la ciudad, los cruces con $x$ y $y$ entre 0 y 3, con el depósito en (0, 0). En algunos cruces hay **obras**: si R-1 entra, se queda atascado, y todas las calles que llegan a ese cruce están, en la práctica, cerradas. R-1 no ve las obras. Lo único que percibe es una **vibración** en el suelo cuando alguno de los cruces vecinos (norte, este, sur u oeste) está en obra. Es el **mundo del wumpus** (*wumpus world*) de los libros de inteligencia artificial, inspirado en el juego de computadora *Hunt the Wumpus* que Gregory Yob escribió en 1973, con otro decorado.

Para escribirlo en lógica, Inés usó dos tipos de **símbolos proposicionales** (*proposition symbols*), letras que representan afirmaciones que pueden ser verdaderas o falsas:

- $O_{x,y}$: «hay obra en el cruce $(x, y)$».
- $V_{x,y}$: «R-1 percibe vibración en el cruce $(x, y)$».

La física del mundo es una regla por cruce. Para el depósito, por ejemplo: $V_{0,0} \Leftrightarrow (O_{0,1} \lor O_{1,0})$, «hay vibración en (0, 0) si y solo si hay obra en (0, 1) o en (1, 0)». A eso se suma lo que R-1 percibe en cada cruce que visita, $V_{x,y}$ o $\lnot V_{x,y}$, y el conocimiento de fondo: $\lnot O_{0,0}$.

Mira cómo razona R-1 en el mundo que armó Inés, con obras en (2, 1) y en (1, 3), que el robot no conoce:

1. En (0, 0) no siente nada. Si no hay vibración, ninguno de los vecinos tiene obra: (0, 1) y (1, 0) son **seguros**.
2. Visita (0, 1) y (0, 2): nada. Ahora son seguros (1, 1), (0, 3) y (1, 2).
3. En (0, 3) siente vibración. Sus vecinos son (0, 2), que ya visitó, y (1, 3). La única explicación posible es **obra en (1, 3)**.
4. En (1, 2) también vibra, pero la obra de (1, 3) ya lo explica: no puede saber nada de (2, 2).
5. En (1, 1) vibra. Sus vecinos (1, 0), (1, 2) y (0, 1) son seguros, así que queda uno solo: **obra en (2, 1)**.
6. En (1, 0) no siente nada: (2, 0) es seguro. En (2, 0) vibra, pero la obra de (2, 1) lo explica.

Al final, R-1 visitó ocho cruces seguros, ubicó las dos obras y no sabe nada de los seis cruces del fondo, porque para llegar a ellos tendría que pasar por un cruce que no puede demostrar que sea seguro. Un agente lógico prudente no arriesga: si no puede deducir que algo es seguro, no lo hace.

*Diagrama: **Lo que R-1 deduce en la esquina en obras.** La cuadrícula de 4 × 4 cruces, con el depósito en (0, 0). En verde, los ocho cruces visitados, numerados en el orden de la visita, con una onda donde hubo vibración; en rojo, las obras deducidas, (1, 3) y (2, 1); con signo de pregunta, los seis cruces de los que la base no puede decir nada. A la derecha, las dos deducciones clave, escritas en lógica.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/08-agentes-logicos.html#08-diagrama-2))

> **Laboratorio interactivo: El mundo de las calles cerradas: el robot recibe percepciones y la base de conocimiento marca qué celdas son seguras**
>
> Pulsa «Un paso» para que R-1 visite el cruce seguro más cercano: la base recibe la percepción y el motor revisa todos sus modelos. En cada cruce de la frontera, la lectura dice en cuántos modelos de la base hay obra ahí: si en ninguno, es seguro; si en todos, hay obra; si en algunos, no se sabe. Pulsa «Otro mundo» para mover las obras y «Mostrar las obras» para comparar lo deducido con la verdad. ¿Hay mundos donde R-1 no puede salir del depósito?
>
> Toca un cruce seguro para mandar a R-1 ahí.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/08-agentes-logicos.html#08-lab-1

## Lógica proposicional en una línea: sintaxis y modelos (completa en Lógica simbólica)

La **lógica proposicional** (*propositional logic*) es el lenguaje de la base de Inés. En una línea: las oraciones se arman con símbolos y cinco **conectivos** (*connectives*), la negación $\lnot$ («no»), la conjunción $\land$ («y»), la disyunción $\lor$ («o»), la implicación $\Rightarrow$ («si…, entonces») y la equivalencia $\Leftrightarrow$ («si y solo si»); y un **modelo** (*model*) es una asignación de verdadero o falso a cada símbolo, con la que cada oración resulta verdadera o falsa según sus **tablas de verdad** (*truth tables*). La sintaxis completa, la semántica, las formas normales y los sistemas de demostración se estudian en [Lógica simbólica](https://aaramirez.github.io/logica-simbolica/temario.html).

Para este capítulo basta con una idea: un modelo es un «mundo posible». En la esquina de 4 × 4 hay 16 símbolos $O$, uno por cruce, así que hay $2^{16} = 65.536$ maneras de repartir obras. Cada percepción descarta algunos de esos mundos. Saber algo es haber descartado todos los mundos donde ese algo es falso.

## Consecuencia lógica y verificación de modelos

Se dice que la base **implica** una oración $\alpha$, o que $\alpha$ es **consecuencia lógica** (*logical entailment*) de la base, y se escribe $KB \models \alpha$, si $\alpha$ es verdadera **en todos los modelos** en que la base es verdadera. Dicho con los mundos posibles: entre todos los mundos que la base todavía no descartó, no queda ninguno donde $\alpha$ sea falsa.

*Diagrama: **Consecuencia lógica como inclusión de conjuntos.** A la izquierda, el conjunto de todos los modelos (los repartos posibles de obras alrededor de lo visitado) y, adentro, los modelos de la base después de visitar (0, 0), (0, 1) y (0, 2) y de sentir vibración en (0, 3). Los modelos de la base están todos dentro del conjunto donde «hay obra en (1, 3)» es verdadera: por eso la base la implica. A la derecha, la oración «hay obra en (2, 2)»: algunos modelos de la base la cumplen y otros no, así que no se deduce, ni ella ni su negación.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/08-agentes-logicos.html#08-diagrama-3))

La forma más directa de comprobar $KB \models \alpha$ es la **verificación de modelos** (*model checking*): recorrer todos los modelos, quedarse con los que hacen verdadera la base y revisar que en todos ellos $\alpha$ también lo sea. Es la tabla de verdad completa. El algoritmo es **correcto** (*sound*): solo deduce lo que de verdad se sigue. Y es **completo** (*complete*): deduce todo lo que se sigue. El problema es el costo: con $n$ símbolos hay $2^n$ modelos, así que el tiempo crece de forma exponencial. Con los 16 cruces de la esquina, 65.536 filas se revisan en un instante; con los 100 cruces de la ciudad completa serían $2^{100}$, más de un millón de billones de billones.

El código del curso usa un truco simple que ayuda mucho: va asignando los símbolos uno por uno y, en cuanto la base ya es falsa con la asignación parcial, corta esa rama. Si (0, 0) no vibra, ningún modelo con obra en (0, 1) sobrevive, y la mitad del árbol desaparece de un golpe. El resultado es el mismo que el de la tabla completa; solo se revisan muchas menos filas.

Hay otra forma de usar la verificación de modelos que conviene conocer. Decidir si $KB \models \alpha$ es lo mismo que decidir que $KB \land \lnot\alpha$ **no tiene ningún modelo**, es decir, que es **insatisfacible** (*unsatisfiable*). Ese cambio de punto de vista, que parece un detalle, es el que conecta a los agentes lógicos con los resolutores de la última sección.

### Práctica (en la terminal): R-1 explora la esquina en obras con el código del curso

Vas a correr el agente lógico del proyecto de ejemplo y a leer, paso a paso, qué le dice a su base y qué deduce. Si ya lo tienes del [capítulo 1](https://aaramirez.github.io/inteligencia-artificial/01-que-es-la-ia.html), entra a la carpeta `iacl-ejemplo` y activa su entorno virtual; si no, estos comandos lo descargan, lo descomprimen y crean el entorno (necesitas Python 3.11 o más nuevo; el proyecto solo usa la biblioteca estándar):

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

1. Corre la práctica del capítulo:

```
# Windows
python -m cap08

# macOS y Linux
python3 -m cap08
```

2. Lee la bitácora de la primera parte: cada «visita» es un decir y cada «deduce» es la respuesta a un preguntar. Al final aparece el mapa con S (seguro visitado), s (seguro sin visitar), O (obra deducida) y ? (sin saber).
3. Mueve las obras y pon una al lado del depósito:

```
# Windows
python -m cap08 --obras "1,0;3,3"

# macOS y Linux
python3 -m cap08 --obras "1,0;3,3"
```

**Qué observar:** con las obras en (2, 1) y (1, 3), R-1 visita ocho cruces, deduce la obra de (1, 3) al sentir vibración en (0, 3) y la de (2, 1) al sentirla en (1, 1), y deja seis cruces con signo de pregunta; la base termina con 17 oraciones y la verificación de modelos revisó 29 modelos en total, gracias a la poda. Con una obra en (1, 0), R-1 siente vibración en el depósito y no puede demostrar que ningún vecino sea seguro: no se mueve. Ninguna regla del programa dice «si vibra en (1, 1), la obra está en (2, 1)»: esa conclusión sale de la física del mundo y de las percepciones.

## Encadenamiento hacia adelante y hacia atrás con cláusulas de Horn

La verificación de modelos sirve para cualquier oración, pero cuesta caro. Muchas bases de conocimiento reales tienen una forma restringida que permite razonar mucho más rápido. Una **cláusula de Horn** (*Horn clause*), llamada así por el lógico Alfred Horn, es una disyunción con a lo sumo un literal positivo. Las más útiles son las **cláusulas definidas** (*definite clauses*), con exactamente uno, que se leen como reglas:

$$
\text{PaqueteCargado} \land \text{BateriaOk} \land \text{RutaLibre} \Rightarrow \text{PuedeSalir}
$$

Las premisas, unidas con «y», van a la izquierda y la conclusión, una sola, a la derecha. Un **hecho** (*fact*) es una cláusula sin premisas: $\text{PaqueteCargado}$. Inés escribió así la lista de verificación de salida de R-1. Puede salir si el paquete está cargado, la batería bien y la ruta libre; la batería está bien si su sensor está en verde; la ruta está libre si no tiene obras ni cierres; no hay cierres si el mapa está actualizado; no hay obras si llegó el reporte municipal. Y agregó una regla que no tiene nada que ver con salir: si llueve, llevar cubierta.

Con cláusulas definidas hay dos maneras de razonar:

- El **encadenamiento hacia adelante** (*forward chaining*) parte de los hechos. Cada regla lleva la cuenta de cuántas premisas le faltan; cuando una premisa se prueba, la cuenta baja, y cuando llega a cero, la regla **se dispara** y su conclusión pasa a ser un hecho nuevo, que a su vez puede disparar otras reglas. Termina cuando aparece la consulta o cuando ya nada se dispara. Es un razonamiento **guiado por los datos** (*data-driven*), y corre en tiempo lineal en el tamaño de la base.
- El **encadenamiento hacia atrás** (*backward chaining*) parte de la consulta. Para probar $\text{PuedeSalir}$, busca una regla que la concluya y trata de probar sus premisas, cada una de la misma manera, hasta llegar a hechos. Es un razonamiento **guiado por la meta** (*goal-directed*): solo toca lo que hace falta para responder la pregunta.

*Diagrama: **Las reglas de salida de R-1 como un grafo Y-O.** Abajo, los hechos (paquete cargado, sensor de batería en verde, reporte municipal, mapa actualizado, llueve). Arriba, lo que se deduce, hasta «Puede salir». Cada círculo «y» es una regla que necesita todas sus premisas. Los números ① a ⑥ muestran el orden en que el encadenamiento hacia adelante del código dispara las reglas: primero las que solo dependen de hechos, después las que dependen de lo recién deducido. En gris, la regla de la lluvia (④): el encadenamiento hacia adelante la dispara («llevar cubierta») aunque no sirve para la consulta; el encadenamiento hacia atrás nunca la mira.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/08-agentes-logicos.html#08-diagrama-4))

El día en que cayó el sistema de la alcaldía, el hecho $\text{ReporteMunicipal}$ no estaba en la base: la cadena se cortaba en $\text{SinObrasEnRuta}$ y R-1 no podía probar $\text{PuedeSalir}$. Por eso Inés pasó al modo de exploración de la sección anterior, donde R-1 deduce por su cuenta qué cruces son seguros.

Los dos encadenamientos son correctos y, para cláusulas definidas, completos. La diferencia es práctica. El encadenamiento hacia adelante conviene cuando llegan datos nuevos todo el tiempo y se quiere saber todo lo que se sigue de ellos: es como funcionan los motores de reglas de producción del [capítulo 10](https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html). El hacia atrás conviene cuando hay una pregunta concreta, y su costo puede ser mucho menor que el tamaño de la base. Es la forma de razonar del lenguaje Prolog, que se estudia en [Lógica simbólica](https://aaramirez.github.io/logica-simbolica/temario.html); su versión con variables, la de primer orden, es tema del [capítulo 9](https://aaramirez.github.io/inteligencia-artificial/09-primer-orden.html).

> **Laboratorio interactivo: Encadenamiento hacia adelante y hacia atrás: mira qué reglas se disparan y en qué orden**
>
> Elige la consulta y el método, y pulsa «Un paso». Hacia adelante, mira cómo cada hecho nuevo baja la cuenta de premisas de las reglas y cuáles se disparan, incluida la de la lluvia, que no hacía falta. Hacia atrás, mira cómo la consulta se parte en submetas. Después desmarca un hecho (por ejemplo, «ReporteMunicipal», lo que pasó el día en que cayó el sistema de la alcaldía) y vuelve a preguntar: ¿qué regla deja de dispararse y dónde se corta la cadena?
>
> Hechos de la base (desmarca uno para quitarlo):
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/08-agentes-logicos.html#08-lab-2

### Práctica (en la terminal): Las reglas de salida de R-1 con encadenamiento

Con el proyecto `iacl-ejemplo`, vas a correr los dos encadenamientos sobre la base de salida de R-1 con el módulo `logica` del código, y a quitar un hecho para ver dónde se corta la cadena. Guarda este programa como `salida.py` en la carpeta `iacl-ejemplo`:

```
"""Las reglas de salida de R-1 (las de cap08) con encadenamiento hacia adelante y hacia atrás."""
from logica.proposicional import BaseHorn

reglas = [
    "PaqueteCargado & BateriaOk & RutaLibre => PuedeSalir",
    "SensorBateriaVerde => BateriaOk",
    "SinObrasEnRuta & SinCierresEnRuta => RutaLibre",
    "MapaActualizado => SinCierresEnRuta",
    "ReporteMunicipal => SinObrasEnRuta",
    "Llueve => LlevarCubierta",
]
hechos = ["PaqueteCargado", "SensorBateriaVerde", "MapaActualizado", "ReporteMunicipal", "Llueve"]

base = BaseHorn(hechos + reglas)
for nombre, traza in (("ADELANTE", base.adelante("PuedeSalir")), ("ATRAS", base.atras("PuedeSalir"))):
    print(f"--- {nombre}: {'se deduce' if traza.resultado else 'NO se deduce'}")
    for paso in traza.pasos:
        print(paso)

sin_reporte = BaseHorn([h for h in hechos if h != "ReporteMunicipal"] + reglas)
print("\nSin el reporte municipal, ¿puede salir?", sin_reporte.adelante("PuedeSalir").resultado)
print(sin_reporte.atras("PuedeSalir").pasos[-1])
```

Córrelo, y después pide a la práctica del capítulo otra consulta:

```
# Windows
python salida.py
python -m cap08 --pregunta LlevarCubierta

# macOS y Linux
python3 salida.py
python3 -m cap08 --pregunta LlevarCubierta
```

**Qué observar:** hacia adelante se disparan seis reglas, desde los hechos hasta «PuedeSalir», y una de ellas es «Llueve => LlevarCubierta», que no tenía nada que ver con la pregunta. Hacia atrás, la traza empieza en «meta PuedeSalir», baja por submetas y nunca menciona la lluvia. Sin el reporte municipal, «SinObrasEnRuta» no se prueba, la cadena se corta y R-1 no sale. Con la consulta «LlevarCubierta», hacia atrás basta una regla.

## Del agente lógico a SAT: por qué importan los resolutores modernos (DPLL y CDCL están en Lógica simbólica)

La sección de verificación de modelos terminó con una equivalencia: $KB \models \alpha$ si y solo si $KB \land \lnot\alpha$ no tiene modelos. Preguntar si una fórmula tiene algún modelo es el **problema de satisfacibilidad booleana** (*Boolean satisfiability problem*, SAT), y es el problema más estudiado de la computación. En 1971 Stephen Cook demostró que es **NP-completo** (*NP-complete*): no se conoce ningún algoritmo que lo resuelva rápido en todos los casos, y si alguien lo encontrara, serviría para miles de problemas más. Por eso todo agente lógico que razone en lógica proposicional general hereda, en el peor caso, un costo exponencial.

Lo sorprendente es lo bien que funcionan, en la práctica, los **resolutores SAT** (*SAT solvers*). La línea viene de lejos: el procedimiento de Davis y Putnam (1960) y su versión mejorada por Davis, Logemann y Loveland (1962), conocida como **DPLL**, que busca con vuelta atrás y propaga las cláusulas que quedan con un solo literal, igual que la propagación del [capítulo 7](https://aaramirez.github.io/inteligencia-artificial/07-restricciones.html). A fines de los años 90, GRASP (1996) y después Chaff (2001) agregaron el **aprendizaje de cláusulas a partir de conflictos** (*conflict-driven clause learning*, CDCL): cuando la búsqueda choca, analiza por qué, agrega una cláusula nueva que impide repetir ese error y salta directo a la decisión culpable. Hay también resolutores de búsqueda local, como WalkSAT, primos del algoritmo de mínimos conflictos. Cómo funcionan por dentro DPLL y CDCL, con sus estructuras de datos, se estudia en [Lógica simbólica](https://aaramirez.github.io/logica-simbolica/temario.html).

*Diagrama: **De la consulta del agente al resolutor SAT.** A la izquierda, la pregunta del agente: «¿la base implica que (2, 0) es seguro?». En el medio, la traducción: se agrega a la base la negación de la consulta y se pregunta si el conjunto tiene algún modelo. A la derecha, las dos respuestas posibles del resolutor: «insatisfacible» (no hay ningún mundo donde la base sea verdadera y (2, 0) tenga obra: la consulta se deduce) o «satisfacible», con un modelo de ejemplo que sirve de contraejemplo. Abajo, la línea de los resolutores: Davis-Putnam (1960), DPLL (1962), GRASP (1996), Chaff (2001), y los de hoy.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/08-agentes-logicos.html#08-diagrama-5))

Hoy los resolutores CDCL, como MiniSat, CaDiCaL o Kissat, resuelven fórmulas con millones de variables y cláusulas que vienen de problemas industriales. Se usan para verificar que un diseño de chip hace lo que debe antes de fabricarlo; para encontrar errores en programas con verificación acotada de modelos; para resolver las dependencias de paquetes de software, como hacen los gestores de paquetes de varias distribuciones de Linux con la biblioteca libsolv; y para planificar, traduciendo un problema de planificación a una fórmula, la idea de SATPlan (Henry Kautz y Bart Selman, 1992) que reaparece en el [capítulo 13](https://aaramirez.github.io/inteligencia-artificial/13-planificacion.html). Cada año, la competencia internacional de SAT publica las fórmulas de prueba y los resultados de los mejores resolutores.

> **Un caso real.** Cuando instalas un programa en una distribución de Linux como Fedora u openSUSE, el gestor de paquetes tiene que elegir versiones de decenas de bibliotecas que sean compatibles entre sí: el paquete A necesita B en versión 2 o más, B en versión 3 choca con C, y así. Ese problema es NP-completo y se escribe naturalmente como una fórmula proposicional: un símbolo por cada versión de cada paquete, cláusulas para «si instalo A, instalo alguna versión aceptable de B» y para «no instalo dos versiones que chocan». DNF, el gestor de Fedora, y zypper, el de openSUSE, delegan esa decisión en libsolv, una biblioteca de código abierto que resuelve la fórmula con técnicas de resolutores SAT. Cada vez que el gestor dice «estas son las dependencias que se van a instalar», detrás hubo una consulta de consecuencia lógica.

> **En la práctica.** **El día sin lista de obras.** Con el sistema de la alcaldía caído, R-1 recorrió la esquina noroeste deduciendo qué cruces eran seguros y entregó los paquetes de esa zona sin atascarse ni una vez. No llegó a los seis cruces del fondo: Inés revisó la bitácora y vio que la base no podía demostrar que fueran seguros, así que esos paquetes salieron por la tarde, cuando volvió la lista. Lo que más le gustó a Inés fue que, para enseñarle a R-1 la regla de las vibraciones, no tuvo que reprogramar nada: se la dijo a la base. Y lo que le preocupó fue la cuenta de los modelos: para la ciudad entera, la tabla de verdad no alcanza, y el siguiente paso es usar un resolutor SAT o escribir las reglas en primer orden.

## La idea clave

Un agente basado en conocimiento guarda lo que sabe como oraciones en una base, le **dice** lo que percibe y le **pregunta** qué hacer; la inferencia saca lo que no está escrito. En lógica proposicional, una oración se sigue de la base si es verdadera en todos los modelos de la base, y la verificación de modelos lo comprueba recorriéndolos: es correcta y completa, pero exponencial. Con cláusulas de Horn, el encadenamiento hacia adelante parte de los hechos y el hacia atrás parte de la meta, los dos en tiempo lineal. Preguntar si la base implica algo es preguntar si la base junto con su negación es insatisfacible: el problema SAT, que los resolutores DPLL y CDCL resuelven hoy a escala industrial. Un agente lógico no programa cada caso: escribe lo que sabe y deduce el resto.

## Pruébate

### Pruébate

- **¿Qué hacen las operaciones decir y preguntar de un agente basado en conocimiento?**
  Respuesta: Decir agrega una oración a la base (conocimiento de fondo o una percepción); preguntar consulta si una oración se deduce de la base, aunque no esté escrita.
- **R-1 está en (0, 0) y no siente vibración. ¿Qué puede deducir y por qué?**
  Respuesta: Que (0, 1) y (1, 0) no tienen obra: por la regla V(0,0) ⇔ O(0,1) ∨ O(1,0), si V(0,0) es falsa, las dos obras tienen que ser falsas.
- **¿Qué significa que KB ⊨ α?**
  Respuesta: Que α es verdadera en todos los modelos en que la base es verdadera: no queda ningún mundo posible compatible con la base donde α sea falsa.
- **Una base tiene 20 símbolos. ¿Cuántos modelos revisa la verificación de modelos sin poda?**
  Respuesta: 2^20 = 1.048.576.
- **¿Qué diferencia hay entre el encadenamiento hacia adelante y hacia atrás?**
  Respuesta: Hacia adelante parte de los hechos y dispara reglas hasta llegar a la consulta (guiado por los datos, puede deducir cosas que no hacían falta). Hacia atrás parte de la consulta y la reduce a submetas hasta llegar a hechos (guiado por la meta, solo toca lo necesario).
- **¿Cómo se traduce la pregunta «¿KB ⊨ α?» a un problema SAT?**
  Respuesta: Se pregunta si KB ∧ ¬α es satisfacible. Si no lo es (no tiene ningún modelo), α se deduce de la base; si lo es, el modelo encontrado es un contraejemplo.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la regla de inferencia de resolución y por qué basta ella sola para la lógica proposicional, si las oraciones están en forma normal conjuntiva?
   Pista: busca «resolución proposicional forma normal conjuntiva completitud».
2. ¿Qué es la transición de fase en SAT aleatorio y por qué las fórmulas con unas 4,26 cláusulas por variable son las más difíciles?
   Pista: busca «random 3-SAT phase transition 4.26».
3. ¿Qué es la verificación acotada de modelos (*bounded model checking*) y cómo la usan los fabricantes de chips?
   Pista: busca «bounded model checking SAT hardware verification».
4. ¿Qué es un resolutor SMT y qué agrega sobre un resolutor SAT?
   Pista: busca «SMT solver Z3 satisfiability modulo theories».
5. ¿Qué es la clase de complejidad co-NP y por qué decidir la consecuencia lógica proposicional está en ella?
   Pista: busca «co-NP entailment tautology problem».

## Para saber más

### Para saber más

- [MiniSat](http://minisat.se/) · el resolutor SAT de código abierto más usado para enseñar CDCL, con sus artículos, en inglés
- [SAT Competition](https://satcompetition.github.io/) · la competencia internacional de resolutores SAT, con las fórmulas de prueba y los resultados, en inglés
- [libsolv](https://github.com/openSUSE/libsolv) · la biblioteca que resuelve las dependencias de paquetes con técnicas de SAT, en inglés
- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) · el libro de referencia de Russell y Norvig, con el capítulo de agentes lógicos y el mundo del wumpus, en inglés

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

---

# Redes semánticas, marcos y sistemas expertos

*Antes de que existieran los datos masivos, la IA intentó copiar a los expertos: escribir en reglas lo que sabe un médico o un configurador de computadoras y dejar que un motor las encadene. Este capítulo recorre las representaciones con herencia y valores por defecto, arma el sistema experto que diagnostica por qué R-1 no entregó un paquete y explica por qué esos sistemas cayeron, y por qué siguen funcionando en bancos, aseguradoras y talleres.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html.

## Categorías y herencia: redes semánticas y marcos (*frames*) con valores por defecto

Reparto Ejemplo no tiene solo a R-1. Tiene furgones para los paquetes grandes, bicicletas de carga para el centro y un dron de prueba. Cuando Inés Calderón quiso escribir lo que sabe la empresa sobre sus vehículos, se encontró escribiendo lo mismo una y otra vez: que los furgones tienen ruedas, que las bicicletas tienen ruedas, que R-1 tiene ruedas. El capítulo anterior terminó con esa incomodidad: la lógica de primer orden puede decirlo todo, pero no tiene una manera natural de decir «lo normal es esto, salvo excepciones».

> **Imagínalo así.** Piensa en cómo le explicas a un niño qué es un pingüino. No le enumeras todo desde cero: le dices «es un ave», y con eso ya sabe que tiene plumas, pico y pone huevos. Después agregas lo raro: «pero no vuela, y nada muy bien». Guardas lo común en la categoría y en el individuo solo lo distinto. Las redes semánticas y los marcos son esa costumbre escrita para una computadora.

Una **red semántica** (*semantic network*) es un grafo cuyos nodos son categorías o individuos y cuyas aristas son relaciones con nombre. La relación más importante es **es-un** (*is-a*): «un robot de reparto es un vehículo autónomo», «un vehículo autónomo es un vehículo de reparto». Ross Quillian la propuso en su tesis de 1966, publicada en 1968, como modelo de la memoria humana: el significado de una palabra estaría en sus conexiones con otras. Al año siguiente, Allan Collins y Quillian midieron que las personas tardan un poco más en confirmar «un canario tiene piel» que «un canario puede cantar», como si tuvieran que subir más eslabones en la red para encontrar el dato.

La red ahorra escritura gracias a la **herencia** (*inheritance*): una propiedad escrita en una categoría vale para todo lo que está debajo. «Tiene ruedas» se escribe una vez, en «vehículo de reparto», y lo heredan los furgones, las bicicletas y R-1. Y la red admite **excepciones** (*exceptions*): si en «dron» se escribe «no tiene ruedas», ese valor más específico **bloquea** el heredado. Esa es la regla de oro de la herencia con excepciones: gana el valor del nodo más específico que diga algo.

*Diagrama: **Una red semántica y un marco de la misma flota.** A la izquierda, la red: categorías unidas por flechas «es un», de lo general (arriba) a lo concreto (abajo), con algunas propiedades escritas en cada nodo; la excepción del dron («sin ruedas») bloquea, en rosa, el valor heredado. A la derecha, el marco de R-1: una ficha con casillas (*slots*), donde cada valor dice si es propio, heredado o por defecto, y una casilla con un procedimiento que calcula la autonomía cuando alguien la pide.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html#10-diagrama-1))

Marvin Minsky propuso en 1974, en «A Framework for Representing Knowledge», una organización parecida pero centrada en fichas. Un **marco** (*frame*) es una estructura con **casillas** (*slots*) que se llenan con valores. Cada casilla puede tener un **valor por defecto** (*default value*), que se usa mientras no se sepa otra cosa, y **procedimientos adosados** (*attached procedures*): un «si se necesita» (*if-needed*) que calcula el valor cuando alguien lo pide y un «si se agrega» (*if-added*) que reacciona cuando el valor cambia. El marco de R-1 hereda del marco «robot de reparto», que hereda de «vehículo autónomo», y su casilla «autonomía» tiene un procedimiento que la calcula con la batería actual. Minsky pensaba en los marcos como estereotipos que se activan al reconocer una situación: al entrar a una habitación ya se espera paredes, techo y una puerta, antes de verlas.

Hay un caso que la herencia simple no resuelve. Si R-1 es a la vez un «robot de reparto» (que, por defecto, no circula de noche, porque va por aceras mal iluminadas) y un «vehículo con luces» (que, por defecto, sí puede), ¿circula de noche? Ninguno de los dos padres es más específico que el otro. Es la versión de reparto del **diamante de Nixon** (*Nixon diamond*), el ejemplo que Raymond Reiter y Giovanni Criscuolo usaron en 1981: Nixon era cuáquero (por defecto, pacifista) y republicano (por defecto, no pacifista). Con herencia múltiple, los valores por defecto pueden chocar, y la red no tiene cómo decidir sin una regla extra de prioridad.

> **Laboratorio interactivo: Red semántica de vehículos de reparto: agrega excepciones y mira cómo se heredan o se bloquean las propiedades**
>
> Toca R-1 y lee la tabla: de dónde viene cada valor y a quién bloquea. Apaga la excepción «un robot de reparto no usa calles» y mira qué hereda R-1 en su lugar. Toca el dron D-2 con y sin la excepción de las ruedas, y el furgón F-7 con y sin su carga propia. Por último, enciende «R-1 también es un vehículo con luces»: ¿qué pasa con «circula de noche» y por qué la red no puede resolverlo sola?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html#10-lab-1

## Ontologías y grafos de conocimiento: lo que quedó de esas ideas

Las redes semánticas de los años 70 tenían un problema que señaló William Woods en 1975, en un artículo titulado «What's in a Link?»: nadie sabía con precisión qué significaba cada flecha. «Es-un» a veces quería decir «es un ejemplar de» (R-1 es un robot de reparto) y a veces «es una subcategoría de» (robot de reparto es un tipo de vehículo), y los programas mezclaban las dos. La respuesta fue darles a las redes una semántica lógica. KL-ONE, de Ronald Brachman y James Schmolze (1985), separó con cuidado las categorías de los individuos, y de esa línea nacieron las **lógicas de descripción** (*description logics*) que el capítulo anterior ubicó en la escalera de la expresividad: un subconjunto decidible de la lógica de primer orden, pensado justamente para hablar de categorías y relaciones.

Sobre esas lógicas se construyeron las **ontologías** (*ontologies*). Tom Gruber las definió en 1993 como «una especificación explícita de una conceptualización»: un vocabulario compartido de clases, relaciones y restricciones sobre un dominio, escrito para que lo entiendan las máquinas. El W3C publicó en 2004 el lenguaje OWL (*Web Ontology Language*), y en 2009 su segunda versión, OWL 2, apoyado en RDF (*Resource Description Framework*, marco de descripción de recursos), que escribe todo como **tripletas** (*triples*) sujeto-predicado-objeto: `R-1 es-un RobotDeAcera`. Para preguntar a esas tripletas existe SPARQL, el lenguaje de consulta de RDF. Las ontologías más grandes viven en medicina y biología: SNOMED CT ordena la terminología clínica y la Gene Ontology describe las funciones de los genes.

Una idea más relajada ganó la industria: el **grafo de conocimiento** (*knowledge graph*). Google lo popularizó en 2012 con el lema «cosas, no cadenas de texto» (*things, not strings*): en lugar de buscar palabras, el buscador reconoce entidades (una persona, una ciudad, una película) y sus relaciones. Ese mismo año nació Wikidata, una base libre de entidades y relaciones que cualquiera puede consultar. Un grafo de conocimiento suele tener menos lógica que una ontología OWL y muchos más datos: miles de millones de tripletas, con herencia por la relación «subclase de» y casi sin razonamiento automático. Es la red semántica de Quillian, con escala de internet. Las bases de datos orientadas a grafos que los guardan, como Neo4j, son parte del curso [Bases de datos](https://aaramirez.github.io/bases-de-datos/temario.html).

### Práctica (en el navegador): La herencia en Wikidata: subclases y herencia múltiple

Vas a consultar la jerarquía de categorías de Wikidata con SPARQL, en su servicio público de consultas, que no pide registro. Mirarás los padres de una categoría y cuántos ancestros acumula.

1. Abre https://query.wikidata.org/ y borra la consulta de ejemplo.
2. Pega esta consulta, que pide los padres directos de «bicicleta» (Q11442) por la relación «subclase de» (P279), y pulsa el botón de ejecutar (el triángulo):

```
SELECT ?padre ?padreLabel WHERE {
  wd:Q11442 wdt:P279 ?padre .
  SERVICE wikibase:label { bd:serviceParam wikibase:language "es,en". }
}
```

3. Cambia la segunda línea por `wd:Q11442 wdt:P279* ?padre .` (con un asterisco) y vuelve a ejecutarla: ahora pide todos los ancestros, subiendo cualquier número de eslabones.
4. Cambia el sentido para ver las subclases de «vehículo» (Q42889): `?padre wdt:P279 wd:Q42889 .`

**Qué observar:** la bicicleta tiene varios padres directos a la vez (cuando se escribió este capítulo eran tres: vehículo de dos ruedas, velocípedo y equipamiento deportivo), es decir, herencia múltiple como la de R-1 en el laboratorio. Con el asterisco aparecen alrededor de un centenar de ancestros, algunos muy abstractos: un grafo armado por miles de voluntarios acumula categorías que nadie revisa juntas. Ese desorden es el precio de la escala, y es lo que una ontología con lógica de descripción intenta evitar. Las cifras cambian a medida que la comunidad edita Wikidata.

## Comparar formalismos: qué gana y qué pierde cada uno frente a la lógica

Con tres maneras de representar lo mismo, la pregunta natural es cuál elegir. Inés armó la tabla para su equipo pensando en la flota de Reparto Ejemplo:

*Diagrama: **Cuatro formalismos, cinco preguntas.** Las filas son la lógica de primer orden, las redes semánticas y los marcos, las reglas de producción y las ontologías OWL. Las columnas preguntan si cada uno tiene herencia con excepciones, si su significado es preciso, si el razonamiento siempre termina, si una persona del dominio puede leerlo y dónde vive hoy. Verde es «sí», ámbar «a medias» y rosa «no».* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html#10-diagrama-2))

- La **lógica de primer orden** tiene un significado preciso y es la más expresiva, pero no tiene valores por defecto (es monótona) y su razonamiento puede no terminar.
- Las **redes y los marcos** son fáciles de leer y de mantener, tienen herencia y excepciones de fábrica y son rápidos: buscar una propiedad es subir por un árbol. A cambio, su significado depende del programa que los interpreta, y con herencia múltiple aparecen conflictos sin respuesta.
- Las **reglas de producción**, el tema del resto del capítulo, son la forma más natural de escribir «cuando pase esto, haz aquello», y por eso los expertos las entienden. Su significado depende del orden en que el motor las dispara, algo que la lógica no tiene.
- Las **ontologías OWL** recuperan el significado preciso y garantizan que el razonamiento termine, pero renuncian a las excepciones: OWL es monótono, como la lógica de la que viene.

La moraleja de la tabla es que no hay un ganador. Lo que se ganó con los años fue saber qué preguntar antes de elegir.

## Qué es un sistema experto: base de conocimiento más motor de inferencia

En 1965, en Stanford, Edward Feigenbaum, Bruce Buchanan, el genetista Joshua Lederberg y el químico Carl Djerassi empezaron DENDRAL, un programa que deducía la estructura de una molécula a partir de su espectro de masas. Su descubrimiento fue más filosófico que químico: lo que hacía bueno al programa no era un método de búsqueda ingenioso, sino la cantidad de conocimiento químico específico que tenía escrito. Feigenbaum lo resumió como «en el conocimiento está el poder» y llamó **ingeniería del conocimiento** (*knowledge engineering*) al oficio de extraerlo de los expertos.

De ahí salió la arquitectura de los **sistemas expertos** (*expert systems*): programas que resuelven problemas de un dominio estrecho con el conocimiento de un especialista. Su idea central es separar dos cosas que un programa común mezcla:

- La **base de conocimiento** (*knowledge base*): las reglas del dominio, escritas por el ingeniero del conocimiento junto con el experto. Es el «qué se sabe».
- El **motor de inferencia** (*inference engine*): el programa genérico que encadena las reglas. Es el «cómo se razona», y es el mismo para cualquier dominio.

*Diagrama: **La arquitectura de un sistema experto.** A la izquierda, el usuario conversa con la interfaz: responde preguntas y pide explicaciones. En el centro, el motor de inferencia, que lee la base de conocimiento (reglas, arriba) y escribe en la memoria de trabajo (hechos del caso, abajo). A la derecha, el experto y el ingeniero del conocimiento alimentan la base de reglas con una herramienta de adquisición. El módulo de explicación, junto a la interfaz, lee la traza del motor para responder «¿por qué?» y «¿cómo?».* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html#10-diagrama-3))

La separación tiene una consecuencia práctica: si se borra la base de conocimiento, queda un **cascarón** (*shell*) que sirve para otro dominio. Así nació EMYCIN, el MYCIN vacío, y después una industria entera de cascarones comerciales. A la memoria de trabajo, el motor y la base de reglas se suman dos módulos más: la **interfaz de explicación**, que es lo que más impresionaba de estos sistemas, y la **adquisición del conocimiento** (*knowledge acquisition*), que resultó ser su punto débil.

## Reglas de producción, la memoria de trabajo y el ciclo reconocer-actuar

Una **regla de producción** (*production rule*) tiene la forma «SI condiciones ENTONCES acciones». Las condiciones se comparan con la **memoria de trabajo** (*working memory*), una colección de hechos sobre el caso actual: «la batería está baja», «el paquete es urgente», «hay una calle cerrada en la ruta». Las acciones agregan, cambian o borran hechos de esa memoria, o hacen algo afuera, como mandar una orden al robot. El nombre viene de los sistemas de producción que Allen Newell y Herbert Simon usaron desde los años 60 para modelar cómo resuelven problemas las personas.

A diferencia de una regla lógica, una regla de producción **actúa**: cambia la memoria, y ese cambio puede habilitar o deshabilitar otras reglas. El motor las ejecuta en un bucle llamado **ciclo reconocer-actuar** (*recognize-act cycle*):

1. **Reconocer** (*match*): buscar todas las reglas cuyas condiciones se cumplen con la memoria de trabajo actual. Cada combinación de regla y hechos que la cumplen es una **instanciación** (*instantiation*), y el conjunto de todas se llama **conjunto conflicto** (*conflict set*).
2. **Resolver el conflicto** (*conflict resolution*): elegir una sola instanciación.
3. **Actuar** (*act*): ejecutar sus acciones, que cambian la memoria, y volver al paso 1.

El ciclo termina cuando el conjunto conflicto queda vacío o cuando una regla manda detenerse.

*Diagrama: **El ciclo reconocer-actuar.** Tres cajas en un círculo: reconocer (compara todas las reglas con la memoria y arma el conjunto conflicto), resolver el conflicto (elige una instanciación con una estrategia) y actuar (agrega o borra hechos). Abajo, la memoria de trabajo con cada hecho y la hora en que entró, que usa la estrategia de recencia. A la derecha, las cuatro estrategias más comunes: refracción, orden, especificidad y recencia. Una salida sale del primer paso cuando el conjunto conflicto queda vacío.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html#10-diagrama-4))

El paso 2 es donde se esconde el comportamiento del sistema. Las estrategias clásicas son cuatro, y los motores reales las combinan:

- **Refracción** (*refraction*): una regla no se vuelve a disparar con los mismos hechos. Sin ella, una regla que se cumple se dispararía para siempre.
- **Orden** (*rule order*): gana la regla que está primero en la lista. Es simple y predecible, pero vuelve frágil a la base: insertar una regla en otro lugar cambia las conclusiones.
- **Especificidad** (*specificity*): gana la regla con más condiciones, porque se supone que describe un caso más particular. Así se escriben excepciones: «si el paquete es urgente, entrégalo» y, más específica, «si es urgente y la batería está baja, entrégalo y recarga».
- **Recencia** (*recency*): gana la regla que usa el hecho que entró más recientemente a la memoria. Así el sistema sigue una línea de razonamiento en lugar de saltar de un tema a otro.

Muchos motores agregan una quinta, la **prioridad** o **saliencia** (*salience*): un número que el autor le pone a cada regla para que unas ganen siempre sobre otras. CLIPS y Drools la usan, y es la forma más directa de imponer un orden sin depender de dónde está escrita cada regla.

El reconocer es la parte cara. Con miles de reglas y miles de hechos, comparar todo contra todo en cada ciclo es inviable. Charles Forgy resolvió el problema en su tesis de 1979 en Carnegie Mellon con el **algoritmo Rete** (*Rete algorithm*, de la palabra latina para «red»): compila las condiciones de todas las reglas en una red de nodos que guarda las coincidencias parciales, de modo que en cada ciclo solo se procesa lo que cambió en la memoria. Forgy lo usó en OPS5 (1981), el lenguaje en que se escribió XCON, y sus descendientes siguen dentro de los motores de reglas actuales.

> **Laboratorio interactivo: Cambia el orden de las reglas y la estrategia de resolución de conflictos y mira cómo cambia la conclusión**
>
> Con los tres hechos iniciales, pulsa «Hasta que no quede nada» con cada estrategia y anota la decisión de R-1: con «Orden», «Especificidad» y «Recencia» salen tres decisiones distintas con las mismas reglas y los mismos hechos. Vuelve a «Orden» y sube P3 al primer lugar: ¿qué cambia? Con «Recencia», sigue ciclo a ciclo cómo el hecho nuevo de cada disparo atrae al siguiente. Agrega la lluvia: ¿cambia la decisión o solo el camino?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html#10-lab-3

### Práctica (en la terminal): El sistema experto del curso: por qué, cómo y cuatro estrategias

Vas a correr el mini sistema experto del proyecto `iacl-ejemplo`, que diagnostica por qué R-1 no entrega con reglas y factores de certeza, y a comparar las estrategias de resolución de conflictos. Usa la carpeta del proyecto con el entorno activado, como en la práctica del capítulo 9 (si no la tienes, los comandos de descarga están allí).

1. Corre la consulta de ejemplo, que ya trae las respuestas del operador:

```
python -m cap10
```

2. Lee la salida en orden: cada pregunta con su «por qué» (qué regla está probando y para qué meta), los diagnósticos con su factor de certeza, el árbol del «cómo» de cada uno y, al final, una tabla con el diagnóstico al que llega el encadenamiento hacia adelante con cada estrategia.
3. Ahora responde tú: el programa pregunta y acepta `s`, `n` o `por qué`. Abre también `expertos/reglas_r1.txt` para ver las reglas que usa.

```
python -m cap10 --interactivo
```

4. Para ver la herencia con marcos de la primera sección, pide la red de vehículos:

```
python -m cap10 --red
```

**Qué observar:** el «por qué» encadena dos niveles, como el WHY repetido de MYCIN: la regla que necesita el dato y la regla de diagnóstico que necesita esa conclusión. El «cómo» baja por el mismo árbol hasta las respuestas del operador. Con los mismos cuatro hechos, las estrategias de orden y de prioridad mandan a R-1 a recargar, la de especificidad pide una grúa y la de recencia, recalibrar el GPS: cuatro estrategias, tres diagnósticos, igual que en el laboratorio. En la red de marcos, R-1 hereda sus valores del marco «robot de reparto», y el rival Veloz tiene su propia velocidad máxima, que bloquea la heredada.

## MYCIN, XCON y los factores de certeza; el cuello de botella de adquirir el conocimiento

### MYCIN: diagnosticar con incertidumbre

MYCIN fue la tesis doctoral de Edward Shortliffe en Stanford, dirigida por Bruce Buchanan y Stanley Cohen y desarrollada durante la primera mitad de los años 70. Ayudaba a elegir antibióticos para infecciones bacterianas de la sangre: preguntaba al médico por los síntomas y los resultados de laboratorio, deducía qué bacteria podía ser la causa y recomendaba un tratamiento. Tenía unas 600 reglas, escritas en Lisp, y razonaba **hacia atrás**: partía de cada hipótesis («¿es *Pseudomonas*?») y preguntaba solo lo necesario para confirmarla o descartarla.

Un médico rara vez está seguro, y MYCIN necesitaba decir «esto sugiere débilmente aquello». Shortliffe y Buchanan inventaron para eso los **factores de certeza** (*certainty factors*), números entre −1 (seguro que no) y +1 (seguro que sí), con 0 para «no sé». Cada regla tiene su factor, como esta, traducida de la regla 52 del libro de MYCIN: «si el cultivo es de sangre, la tinción de Gram es negativa, el organismo tiene forma de bastón y el paciente tiene quemaduras graves, hay evidencia débilmente sugestiva (0,4) de que el organismo es *Pseudomonas*». El cálculo tiene tres pasos:

1. El factor de una premisa con varias condiciones unidas por «y» es el **mínimo** de los factores de sus condiciones.
2. Si ese mínimo no supera un umbral (0,2 en MYCIN), la regla no se dispara. Si lo supera, la conclusión recibe el factor de la premisa multiplicado por el de la regla.
3. Si dos reglas concluyen lo mismo, sus factores se **combinan**. Con dos factores positivos, `a + b · (1 − a)`: cada evidencia nueva acerca a 1, sin llegar nunca. Con signos opuestos, `(a + b) / (1 − mín(|a|, |b|))`.

*Diagrama: **Cómo se combinan los factores de certeza.** Arriba, dos reglas del diagnóstico de R-1 que concluyen «calle bloqueada»: la primera aporta 0,6 × 0,8 = 0,48 y la segunda, 0,6 × 0,5 = 0,30. En el centro, la combinación: 0,48 + 0,30 · (1 − 0,48) = 0,64, dibujada como una barra que crece hacia 1 sin alcanzarlo. Abajo, una regla en contra (−0,24) que baja la sospecha de «sensor sucio» de 0,70 a 0,61 con la fórmula de signos opuestos.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html#10-diagrama-5))

La combinación es conmutativa: no importa en qué orden lleguen las reglas. Eso la hacía práctica. Pero no es probabilidad. David Heckerman mostró a mediados de los 80 que los factores de certeza equivalen a suponer que todas las evidencias son independientes entre sí, una suposición que en medicina casi nunca se cumple, y que pueden dar resultados incoherentes cuando la misma evidencia llega por dos caminos. El propio grupo de Stanford reconoció el problema. La respuesta de fondo fueron las redes bayesianas del capítulo 11, que también sirven para diagnosticar pero llevan la cuenta de qué depende de qué.

¿Funcionaba? En una evaluación de 1979, publicada por Victor Yu y colaboradores, ocho especialistas en enfermedades infecciosas juzgaron a ciegas las recomendaciones para diez casos, sin saber cuál venía de MYCIN. Las de MYCIN fueron aceptables en el 65 % de los juicios; las de cinco médicos de la facultad, entre el 42,5 % y el 62,5 %. Aun así, MYCIN nunca se usó con pacientes: funcionaba solo, en una terminal donde el médico tenía que escribir decenas de respuestas, y no estaba claro quién sería responsable de un error.

> **Laboratorio interactivo: Mini sistema experto que diagnostica por qué el robot no entrega: responde preguntas y pide la explicación de cada conclusión**
>
> Contesta como si operaras a R-1 y, antes de responder, pulsa «¿Por qué?» en alguna pregunta: el sistema dice qué hipótesis está probando y con qué regla. Al terminar, pide «¿Cómo?» en la causa ganadora. Después usa el caso de ejemplo y compara «calle bloqueada» con «sensor sucio»: ¿qué regla en contra decide el empate? Prueba también a responder «No sé» a la primera pregunta: ¿cuántas preguntas te ahorra?
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html#10-lab-2

### XCON: el primer éxito comercial

En 1978, John McDermott, de Carnegie Mellon, empezó a escribir para Digital Equipment Corporation (DEC) un sistema que configurara computadoras VAX. Un pedido de VAX-11/780 podía combinar cientos de piezas (gabinetes, tarjetas, cables, unidades de disco) con restricciones de espacio, consumo y compatibilidad, y los técnicos se equivocaban seguido. El sistema se llamó R1 en la universidad y XCON (*eXpert CONfigurer*) dentro de DEC, se escribió en OPS5 y empezó a usarse en 1980 en la planta de Salem, en New Hampshire. A diferencia de MYCIN, razonaba **hacia adelante**: partía del pedido y agregaba componentes hasta completar una configuración.

Para 1986 había procesado 80.000 pedidos con un 95 % a 98 % de configuraciones correctas, y DEC estimaba que le ahorraba decenas de millones de dólares al año. Fue el caso que convenció a la industria: a mediados de los 80 casi toda gran empresa tenía un grupo de IA, y en 1982 Japón lanzó su proyecto de computadoras de quinta generación, centrado en la programación lógica.

### El cuello de botella

XCON también mostró el costo. Tenía 772 reglas en 1980, según el primer artículo de McDermott, 6.200 en 1987 y más de 10.000 en 1989, porque cada producto nuevo de DEC traía restricciones nuevas. Mantener esa base exigía un equipo permanente, y cada regla agregada podía interferir con otras de maneras difíciles de prever. El problema de fondo tenía nombre: el **cuello de botella de la adquisición del conocimiento** (*knowledge acquisition bottleneck*). Los expertos saben más de lo que pueden decir: un médico reconoce un cuadro sin poder enumerar las reglas que usa, y cuando las enuncia, aparecen excepciones a cada paso. Pasar ese saber a reglas tomaba meses de entrevistas, y nunca terminaba.

## Explicar el razonamiento: el «por qué» y el «cómo»

Lo que más sorprendía a quien usaba MYCIN era que se podía discutir con él. En cualquier momento, el médico podía escribir:

- **WHY** («¿por qué?») ante una pregunta: MYCIN respondía qué hipótesis estaba tratando de establecer y qué regla necesitaba ese dato. «Pregunto por la tinción porque intento saber si el organismo es *Pseudomonas*, y la regla 52 lo concluye si el cultivo es de sangre, la tinción es negativa y…». Un segundo WHY subía un nivel más en el árbol de metas.
- **HOW** («¿cómo?») ante una conclusión: MYCIN mostraba qué reglas la habían producido y con qué hechos, y se podía preguntar a su vez cómo se había llegado a cada uno de esos hechos.

*Diagrama: **Cómo se arma una explicación.** En el centro, el árbol de metas del diagnóstico de R-1: la meta «causa = calle bloqueada», debajo las reglas R5 y R6, y debajo de cada una sus condiciones con la respuesta del usuario. La flecha «¿por qué?» sube por el árbol desde una pregunta pendiente hasta la meta que la motiva. La flecha «¿cómo?» baja desde una conclusión hasta los hechos que la sostienen. Las dos recorren la misma estructura: la traza que el motor guardó mientras razonaba.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html#10-diagrama-6))

La clave es que la explicación no se escribe aparte: sale de la traza del razonamiento. Como cada conclusión vino de una regla con nombre y cada condición de un hecho con origen, el motor puede recorrer ese árbol hacia arriba (por qué) o hacia abajo (cómo). Randall Davis llevó la idea más lejos en 1976 con TEIRESIAS, que usaba las explicaciones de MYCIN para que un experto encontrara la regla equivocada en un diagnóstico erróneo y la corrigiera conversando con el sistema.

Las explicaciones tienen límites. Muestran la cadena de reglas, pero no el porqué de cada regla: MYCIN podía decir que usó la regla 52, no por qué los pacientes quemados son propensos a *Pseudomonas*. William Clancey lo comprobó al intentar usar MYCIN para enseñar a estudiantes de medicina con GUIDON: las reglas guardaban el qué, pero el conocimiento causal que las justificaba se había quedado en la cabeza de los expertos. Aun así, esa transparencia es lo que hoy se busca en sistemas que deciden sobre personas, como un crédito o un seguro. Una regla que se disparó se puede mostrar y auditar.

## Por qué cayeron y dónde siguen: motores de reglas de negocio y sistemas de diagnóstico

A fines de los 80, la burbuja se pinchó. Las razones fueron varias y se reforzaron entre sí:

- **Fragilidad** (*brittleness*): un sistema experto sabía mucho de su dominio y nada fuera de él. Ante un caso un poco distinto de los previstos, no decía «no sé»: daba una respuesta equivocada con la misma seguridad.
- **Mantenimiento**: las bases crecían a miles de reglas que interactuaban de formas imprevistas, como mostró XCON.
- **Sin aprendizaje**: cada regla la escribía una persona. No mejoraban con la experiencia.
- **El mercado del hardware**: muchos sistemas corrían en máquinas Lisp especializadas, y en 1987 las estaciones de trabajo comunes las superaron en precio y rendimiento. Las empresas que las vendían quebraron en pocos años, y el proyecto japonés de quinta generación terminó en 1992 sin cumplir sus metas.

Lo que siguió fue el segundo invierno de la IA, que el capítulo 1 describe. Pero las reglas no desaparecieron; cambiaron de nombre. Hoy se llaman **motores de reglas de negocio** (*business rules engines*) y deciden, en bancos y aseguradoras, si una solicitud de crédito pasa a análisis, cuánto cuesta una póliza o si una transacción se marca como sospechosa. Drools, un motor de código abierto basado en una variante de Rete, y CLIPS, el cascarón que la NASA desarrolló desde 1985 y sigue publicado como software libre, son dos ejemplos públicos. El estándar DMN (*Decision Model and Notation*, modelo y notación de decisiones) del OMG escribe las reglas como tablas de decisión que puede leer y cambiar alguien del área de negocio, sin programar. Los motores antifraude, que combinan reglas como estas con modelos estadísticos, tienen su propio curso en [Motores antifraude](https://aaramirez.github.io/antifraude/temario.html).

En diagnóstico técnico pasa lo mismo: los sistemas que guían a un técnico de mantenimiento por un árbol de preguntas, o que revisan la configuración de una red contra un conjunto de buenas prácticas, son sistemas expertos con otra ropa. Sobreviven donde las reglas son estables, escritas en normas o contratos, y donde explicar la decisión importa tanto como acertarla.

> **Un caso real.** Una aseguradora mediana de la región usa un motor de reglas para la primera revisión de las solicitudes de seguro de auto. Las reglas vienen del manual de suscripción: edad del conductor, historial de siniestros, uso del vehículo, zona. Las escribe el área técnica en tablas de decisión DMN, sin pasar por programadores, y el motor las evalúa en milisegundos cuando entra la solicitud. Si una regla rechaza o deriva el caso a un analista humano, el sistema guarda qué regla fue y con qué datos, que es lo que pide el regulador cuando un cliente reclama. Cuando cambia el manual, se cambia una fila de la tabla, no el código. Lo que el motor no hace es aprender: un modelo estadístico aparte estima el riesgo, y las reglas deciden qué hacer con esa estimación.

> **En la práctica.** **El diagnóstico de R-1, en reglas.** Cuando R-1 empezó a quedarse parado en la calle, el equipo de operaciones de Reparto Ejemplo llamaba a Inés para cada caso. Ella escribió con ellos ocho reglas, como las del laboratorio, y las puso en un sistema que le pregunta al operador lo que no puede leer del registro. Al mes, el operador ya no la llamaba: el sistema hacía las preguntas y, cuando alguien desconfiaba, mostraba con «¿cómo?» las reglas que lo llevaron a cada causa. El día que R-1 se paró frente a una obra bajo la lluvia, el sistema dudó entre «calle bloqueada» y «sensor sucio», con factores muy parecidos. Inés vio en esa duda la frontera de las reglas: la lluvia y la obra no son independientes, y los factores de certeza no lo saben. Para eso hacía falta otra herramienta.

## La idea clave

Las redes semánticas y los marcos guardan lo común en las categorías y lo distinto en los individuos: una propiedad se hereda hacia abajo y una excepción más específica la bloquea, aunque con herencia múltiple los valores por defecto pueden chocar. De esas ideas, con semántica lógica, salieron las ontologías y los grafos de conocimiento de hoy. Un sistema experto separa la base de conocimiento del motor de inferencia, que repite el ciclo reconocer-actuar y elige en cada vuelta una regla del conjunto conflicto; esa elección cambia las conclusiones. MYCIN razonaba hacia atrás con factores de certeza y XCON configuraba computadoras hacia adelante; los dos tropezaron con el cuello de botella de adquirir el conocimiento y con la fragilidad fuera de su dominio. Lo que sobrevivió es su virtud principal, en los motores de reglas de negocio y de diagnóstico: un sistema de reglas es transparente, siempre puede explicar por qué concluyó lo que concluyó.

## Pruébate

### Pruébate

- **¿Qué hace un valor más específico en una red semántica con excepciones?**
  Respuesta: Bloquea el valor heredado de una categoría más general: gana el valor del nodo más cercano al individuo que diga algo sobre esa propiedad.
- **¿Qué es el diamante de Nixon y qué problema muestra?**
  Respuesta: Un individuo con dos padres cuyos valores por defecto se contradicen (cuáquero, pacifista; republicano, no pacifista) sin que ninguno sea más específico. Muestra que la herencia múltiple con valores por defecto puede no tener una respuesta única.
- **¿Qué separa la arquitectura de un sistema experto y para qué sirve esa separación?**
  Respuesta: La base de conocimiento (las reglas del dominio) del motor de inferencia (el programa que las encadena). Sirve para cambiar el conocimiento sin reprogramar y para reutilizar el motor vacío (el cascarón) en otro dominio.
- **Dos reglas concluyen la misma causa con factores 0,6 y 0,5. ¿Cuál es el factor combinado?**
  Respuesta: 0,6 + 0,5 · (1 − 0,6) = 0,6 + 0,2 = 0,8.
- **¿Por qué el algoritmo Rete es más rápido que comparar todas las reglas con todos los hechos en cada ciclo?**
  Respuesta: Porque guarda las coincidencias parciales en una red compilada de las condiciones y, en cada ciclo, solo procesa los hechos que cambiaron.
- **¿Qué diferencia hay entre la explicación «¿por qué?» y la «¿cómo?» de MYCIN?**
  Respuesta: «¿Por qué?» se pide ante una pregunta y sube por el árbol de metas: qué hipótesis y qué regla necesitan ese dato. «¿Cómo?» se pide ante una conclusión y baja: qué reglas y hechos la produjeron.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el razonamiento basado en casos (*case-based reasoning*) y en qué se diferencia de un sistema de reglas?
   Pista: busca «case-based reasoning CBR cycle retrieve reuse revise retain».
2. ¿Qué es la teoría de Dempster-Shafer y cómo representa «no sé» de una manera distinta a un factor de certeza de 0?
   Pista: busca «Dempster-Shafer belief plausibility».
3. ¿Qué es la lógica difusa (*fuzzy logic*) y por qué se usó en controladores de lavadoras y trenes?
   Pista: busca «fuzzy logic Zadeh 1965 Sendai subway».
4. ¿Qué es el encadenamiento hacia atrás con «memoización» (*tabling*) y qué problema de Prolog resuelve?
   Pista: busca «tabling Prolog SLG resolution XSB».
5. ¿Qué son los marcos de lógica (*F-logic*) y cómo mezclan objetos con reglas?
   Pista: busca «F-logic Kifer Lausen 1989».

## Para saber más

### Para saber más

- [Rule-Based Expert Systems: The MYCIN Experiments](https://www.shortliffe.net/Buchanan-Shortliffe-1984/MYCIN%20Book.htm) · el libro de Buchanan y Shortliffe (1984), completo y gratuito, en inglés
- [A Framework for Representing Knowledge](https://dspace.mit.edu/handle/1721.1/6089) · el memorándum de Minsky (1974) que presentó los marcos, en inglés
- [CLIPS](https://www.clipsrules.net/) · el cascarón de sistemas expertos de la NASA, hoy software libre, en inglés
- [Wikidata Query Service](https://query.wikidata.org/) · consultas SPARQL sobre un grafo de conocimiento público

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

---

# Utilidades y decisiones

*Saber que hay un 20 % de probabilidad de lluvia no le dice a R-1 por dónde ir. Para decidir hace falta otra pieza: cuánto vale cada resultado. Este capítulo convierte preferencias en números, elige la acción con la mayor utilidad esperada, muestra cómo cambia la decisión cuando el riesgo pesa y calcula cuándo vale la pena consultar el pronóstico antes de salir.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html.

## Preferencias y utilidad: de lo que se prefiere a un número

Son las ocho de la mañana y R-1 tiene que llevar un paquete desde el depósito, en la esquina noroeste de la ciudad, hasta el punto de entrega C, en pleno centro. Inés Calderón, la ingeniera que programa al robot, ve dos rutas. La **ruta directa** baja por la avenida oeste y entra al centro por la calle de la fila 4: es la ruta más barata del mapa, 15 minutos. El **rodeo por los soportales** esquiva la obra por la fila 3, sube a la fila 1, donde las aceras tienen techo, y baja a C desde el norte: tarda 25 minutos. Hasta aquí, la directa gana sin discusión.

Pero la red bayesiana del capítulo 11 le dice a R-1 que hoy la probabilidad de lluvia es de 0,20. Cuando llueve, el centro se anega, el tránsito se detiene y la ruta directa tarda el triple: 45 minutos. El rodeo, en cambio, va casi todo bajo techo y la lluvia no lo frena: sigue tardando 25. Ahora la elección ya no es obvia. Saber la probabilidad de la lluvia no alcanza para decidir: hace falta saber **cuánto le importa** a R-1 cada resultado.

*Diagrama: **Las dos rutas de R-1 hacia C.** El mapa canónico del curso: 10 × 10 cruces, el depósito arriba a la izquierda (@), las entregas A a F y la recarga (R) en el borde este. Las calles del centro, más gruesas, cuestan 3 minutos; las del anillo medio, 2; las del borde, 1. Las X son calles cerradas: tres de ellas, entre las columnas 2 y 3, son la obra que separa el depósito de A. En azul, la ruta directa, la más barata del mapa: 15 minutos con tiempo seco y 45 con lluvia. En naranja punteado, el rodeo por los soportales: 25 minutos, llueva o no. Que la lluvia triplique la directa y no toque los soportales es una regla de este capítulo, no un dato del archivo del mapa.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html#12-diagrama-1))

La teoría que responde esa pregunta empieza por algo más humilde que los números: las **preferencias** (*preferences*). Entre dos resultados, el agente prefiere uno, prefiere el otro o le dan lo mismo. Los resultados inciertos se describen como **loterías** (*lotteries*): «con probabilidad 0,8 llego en 15 minutos y con 0,2 llego en 45» es una lotería con dos premios. «Llego en 25 minutos seguro» es una lotería con uno solo. Decidir es elegir entre loterías.

> **Imagínalo así.** Piensa en cómo eliges un vuelo. Uno es barato pero sale a las cinco de la mañana; otro es caro y sale a mediodía; un tercero tiene escala y a veces se atrasa. No los comparas con una sola regla («el más barato» o «el más rápido»): sopesas precio, horario y riesgo de atraso, y algún precio te haría cambiar de opinión. La utilidad es ponerle un número a ese sopeso, de modo que el vuelo con más puntos sea el que de verdad prefieres.

En 1944, John von Neumann y Oskar Morgenstern demostraron un resultado que sostiene todo el capítulo. Si las preferencias de un agente entre loterías cumplen cuatro condiciones razonables, existe una función de **utilidad** (*utility*) $U$ que asigna un número a cada resultado, de modo que el agente prefiere una lotería a otra exactamente cuando su utilidad promedio es mayor. Las condiciones, llamadas **axiomas de la utilidad** (*utility axioms*), son:

- **Completitud** (*completeness*): entre dos loterías cualesquiera, el agente prefiere una o le son indiferentes; nunca se queda sin opinión.
- **Transitividad** (*transitivity*): si prefiere A a B y B a C, prefiere A a C. Un agente que no la cumple se puede explotar: pagaría por cambiar C por B, luego B por A y luego A por C, y volvería al principio con menos dinero.
- **Continuidad** (*continuity*): si prefiere A a B y B a C, hay alguna probabilidad $p$ con la que le da lo mismo B seguro que la lotería «A con $p$, C con $1-p$».
- **Independencia** (*independence*): si prefiere A a B, también prefiere una lotería que mezcla A con un tercer resultado C a la que mezcla B con el mismo C, en la misma proporción. Lo que no cambia entre dos opciones no debería decidir entre ellas.

El teorema no dice qué debe preferir el agente: eso lo decide quien lo diseña. Dice que, si sus preferencias son coherentes, se pueden resumir en una sola escala numérica. Y esa escala no es única: si a todas las utilidades se les suma una constante o se las multiplica por un número positivo, las decisiones no cambian, igual que una temperatura dice lo mismo en grados Celsius que en Fahrenheit.

Inés empezó por la utilidad más simple posible: cada minuto en la calle cuenta igual, por batería, por desgaste y porque el robot podría estar haciendo otra entrega. La utilidad de un viaje de $t$ minutos es entonces

$$
U(t) = -\,t
$$

Es negativa porque el tiempo es un costo: un viaje de 15 minutos vale −15 y uno de 45 vale −45, y siempre se prefiere el número más alto, es decir, el viaje más corto.

## Maximizar la utilidad esperada

Con utilidades y probabilidades, la regla de decisión es una sola: elegir la acción con la mayor **utilidad esperada** (*expected utility*), el promedio de las utilidades de sus resultados pesado por sus probabilidades:

$$
UE(a) = \sum_{s} P(s \mid a)\, U(s)
$$

Es el **principio de máxima utilidad esperada** (*maximum expected utility*, MEU), y es la definición precisa del agente racional que el curso viene usando desde el capítulo 1: elegir la acción que maximiza la medida de desempeño **en promedio**, con lo que sabe.

Para R-1, con $P(\text{lluvia}) = 0{,}20$ y $U(t) = -t$:

| Ruta | Sin lluvia (0,8) | Con lluvia (0,2) | Utilidad esperada |
|---|---|---|---|
| Directa | 15 min → −15 | 45 min → −45 | 0,8 · (−15) + 0,2 · (−45) = **−21** |
| Rodeo por los soportales | 25 min → −25 | 25 min → −25 | **−25** |

Gana la directa: en promedio tarda 21 minutos, cuatro menos que el rodeo. Es lo que haría un agente al que solo le importa el promedio.

*Diagrama: **El árbol de decisión de la ruta.** El tiempo corre de izquierda a derecha. El cuadrado es la decisión de R-1: directa o soportales. Cada círculo es un nodo de azar, la lluvia, con sus dos ramas y sus probabilidades (0,8 sin lluvia, 0,2 con lluvia). A la derecha, la utilidad de cada final en minutos negativos: −15 y −45 para la directa, −25 y −25 para el rodeo. Los valores se calculan de derecha a izquierda: cada círculo vale el promedio de sus ramas (−21 y −25) y el cuadrado elige el máximo. La rama de la directa, resaltada, es la decisión; la del rodeo queda tachada.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html#12-diagrama-2))

El árbol de la figura se resuelve de derecha a izquierda, igual que el minimax del capítulo 6, con una diferencia: en los nodos de azar no se toma el mínimo, como si el rival fuera la naturaleza, sino el promedio. Es el mismo cálculo que el expectiminimax de los juegos con dados.

Cuánta lluvia hace falta para cambiar la decisión es una pregunta muy útil, porque las probabilidades casi nunca se conocen con precisión. Las dos utilidades esperadas son iguales cuando $-15 - 30\,p = -25$, es decir, con $p = 1/3$. Por debajo de un 33 % de lluvia conviene la directa; por encima, el rodeo. Con el 20 % de hoy hay un margen razonable, pero un día de pronóstico dudoso puede dar vuelta la decisión. A esa pregunta se la llama **análisis de sensibilidad** (*sensitivity analysis*), y el laboratorio de la sección 4 la muestra en vivo.

### Práctica (en la terminal): La utilidad esperada en el código de ejemplo

Vas a calcular con el proyecto del curso la utilidad esperada de las dos rutas de R-1 y el umbral de lluvia que cambia la decisión. Si todavía no lo tienes, descarga y descomprime el proyecto `iacl-ejemplo` (Python 3.11 o más reciente, sin bibliotecas extra; las instrucciones completas están en su `README.md`).

```
# Windows
cd $HOME\Downloads
Invoke-WebRequest https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip -OutFile iacl-ejemplo.zip
Expand-Archive iacl-ejemplo.zip -DestinationPath . -Force
cd iacl-ejemplo
python -m cap12

# macOS y Linux
cd ~/Downloads
curl -LO https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip
unzip -o iacl-ejemplo.zip
cd iacl-ejemplo
python3 -m cap12
```

1. En la primera tabla, mira las dos filas de la actitud neutral: los minutos esperados de cada ruta, su utilidad esperada y cuál marca `<- elige`.
2. Al final de la salida, busca el umbral de decisión.

**Qué observar:** la salida repite las cifras del texto: −21 para la directa, −25 para los soportales y un umbral de 0,3333, un tercio. Las dos filas de la actitud con aversión al riesgo adelantan la sección siguiente: con los mismos tiempos, eligen los soportales. La probabilidad de lluvia, 0,2, es la misma de la red bayesiana del capítulo 11 (`bayes/red.py`), y los 15 minutos de la directa son la ruta más barata del mapa canónico `mundo/ciudad.json`.

## Actitud ante el riesgo

La directa gana en promedio, pero Inés no quedó tranquila. Una vez de cada cinco, el paquete llega con media hora de atraso, y operaciones le explicó que un atraso de 30 minutos no duele el doble que uno de 15: duele mucho más, porque el cliente pierde la franja, llama para quejarse y quizá no vuelve. ¿Vale lo mismo cada minuto?

La pregunta es vieja. En 1738, Daniel Bernoulli analizó un juego que hoy se conoce como la **paradoja de San Petersburgo** (*St. Petersburg paradox*). Se lanza una moneda hasta que sale cara; si sale en el primer lanzamiento ganas 2 monedas, en el segundo 4, en el tercero 8, y así se duplica. El valor esperado del premio es infinito: $\tfrac12 \cdot 2 + \tfrac14 \cdot 4 + \tfrac18 \cdot 8 + \dots = 1 + 1 + 1 + \dots$. Y sin embargo casi nadie pagaría más de unas pocas monedas por jugar. La explicación de Bernoulli fue que la utilidad del dinero crece cada vez más despacio: la primera moneda que ganas te importa mucho más que la moneda número un millón.

Una utilidad que castiga cada vez más los resultados malos describe a un agente con **aversión al riesgo** (*risk aversion*): prefiere un resultado seguro a una lotería con el mismo valor esperado. Una utilidad que es una recta describe a un agente **neutral al riesgo** (*risk neutral*), al que solo le importa el promedio, como el $U(t) = -t$ de la sección anterior. Y una utilidad que premia cada vez más los resultados buenos describe a uno **amante del riesgo** (*risk seeking*). Con dinero, la aversión se dibuja como una curva cóncava; con tiempo, que es un costo, como una curva que cae cada vez más rápido.

Para R-1, Inés probó una utilidad con aversión al riesgo:

$$
U(t) = -\,e^{\,t/\tau}
$$

La constante $\tau$ (la letra griega tau), en minutos, regula cuánta aversión hay: cuanto más chica, más pesan los atrasos largos. Con $\tau = 10$, un viaje de 15 minutos vale $-e^{1{,}5} \approx -4{,}5$, uno de 25 vale $-12{,}2$ y uno de 45 vale $-90$. Pasar de 15 a 45 minutos cuesta unas once veces más utilidad que pasar de 15 a 25, aunque sean solo tres veces más minutos. Con esa utilidad, la directa tiene una utilidad esperada de $0{,}8 \cdot (-4{,}5) + 0{,}2 \cdot (-90) \approx -21{,}6$ y el rodeo, $-12{,}2$. **Ahora gana el rodeo.** Las probabilidades y los tiempos no cambiaron: cambió cuánto le importa a R-1 el caso malo.

*Diagrama: **Neutral frente a aversión al riesgo, en minutos.** El eje horizontal son los minutos del viaje, de 0 a 50; el vertical, la utilidad, escalada para que las dos curvas coincidan en 0 y en 45 minutos. La recta es la utilidad neutral, −t: cada minuto pesa igual. La curva es la utilidad con aversión, −e^(t/10): casi plana al principio y cada vez más empinada. Sobre el eje, la lotería de la ruta directa (15 minutos con 0,8 y 45 con 0,2): su tiempo esperado es 21 minutos, pero para el agente con aversión vale lo mismo que un viaje seguro de 30,7 minutos, su equivalente cierto. El rodeo, 25 minutos seguros, queda en medio: mejor que 30,7 para el averso, peor que 21 para el neutral.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html#12-diagrama-3))

Dos cifras resumen la actitud de un agente frente a una lotería. El **equivalente cierto** (*certainty equivalent*) es el resultado seguro que le resulta igual de bueno que la lotería. La **prima de riesgo** (*risk premium*) es la diferencia entre el valor esperado de la lotería y su equivalente cierto: cuánto está dispuesto a resignar por eliminar la incertidumbre. Para R-1 con $\tau = 10$, la directa equivale a un viaje seguro de unos 30,7 minutos: la prima de riesgo es de unos 9,7 minutos sobre los 21 del promedio. Como el rodeo tarda 25 seguros, menos que 30,7, el robot lo prefiere. Con $\tau = 40$, en cambio, la aversión es tan leve que la directa equivale a 23,1 minutos y vuelve a ganar.

La aversión al riesgo explica muchas decisiones de empresa. Reparto Ejemplo asegura a R-1 contra averías aunque, en promedio, el seguro cueste más de lo que paga: para una empresa pequeña, perder el robot de golpe es mucho peor que pagar una cuota fija cada mes. Las aseguradoras pueden venderle ese seguro porque, al repartir el riesgo entre miles de clientes, para ellas la utilidad es casi una recta.

Las personas reales no siempre siguen los axiomas. En 1953, Maurice Allais mostró unas apuestas en que la mayoría de la gente elige de un modo que viola el axioma de independencia, y en 1979 Daniel Kahneman y Amos Tversky propusieron la **teoría de las perspectivas** (*prospect theory*): las personas evalúan ganancias y pérdidas respecto de un punto de referencia y sienten las pérdidas con más fuerza que las ganancias del mismo tamaño. Para un agente artificial, eso marca una frontera clara. La utilidad esperada dice cómo **debería** decidir un agente coherente; la psicología describe cómo **deciden** las personas. Un sistema que decide por personas tiene que saber cuál de las dos cosas está modelando.

## Redes de decisión y diagramas de influencia

Un árbol de decisión crece muy rápido: con tres nodos de azar de tres valores y dos decisiones de cuatro opciones, ya tiene cientos de hojas. El capítulo 11 resolvió ese problema para las probabilidades con las redes bayesianas, que guardan solo qué depende de qué. Las **redes de decisión** (*decision networks*), también llamadas **diagramas de influencia** (*influence diagrams*), hacen lo mismo para las decisiones. Los propusieron Ronald Howard y James Matheson en 1981, y usan tres tipos de nodo, los de azar de la red bayesiana y dos nuevos:

- **Nodos de azar** (*chance nodes*), dibujados como óvalos: variables aleatorias, igual que en una red bayesiana, con su tabla de probabilidades condicionales. Aquí, la lluvia y el tiempo de viaje.
- **Nodos de decisión** (*decision nodes*), dibujados como rectángulos: lo que el agente elige. Aquí, la ruta.
- **Nodos de utilidad** (*utility nodes*), dibujados como rombos: la utilidad, como función de sus padres. Aquí, la utilidad depende del tiempo de viaje.

Las flechas que llegan a un nodo de azar significan dependencia, como en el capítulo 11: el tiempo de viaje depende de la ruta y de la lluvia. Las flechas que llegan a un nodo de decisión significan **información**: lo que el agente sabe en el momento de decidir. Si hay una flecha del pronóstico a la ruta, R-1 mira el pronóstico antes de elegir; si no la hay, decide sin mirarlo.

*Diagrama: **El diagrama de influencia de la ruta.** El óvalo «Lluvia» apunta al óvalo «Tiempo de viaje». El rectángulo «Ruta», la decisión de R-1, también apunta a «Tiempo de viaje». El tiempo apunta al rombo «Utilidad», que es −t para el agente neutral o −e^(t/τ) para el que tiene aversión al riesgo. Con línea punteada, el óvalo «Pronóstico», que depende de la lluvia, y la flecha de información del pronóstico a la ruta: si existe, R-1 decide después de mirarlo. Arriba, la leyenda de las formas; dentro de cada nodo, su dato, y al lado del rombo, la regla de utilidad.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html#12-diagrama-4))

Para evaluar una red de decisión se prueba cada valor posible del nodo de decisión: se fija la ruta, se calcula con inferencia bayesiana la distribución de los padres del nodo de utilidad (aquí, el tiempo de viaje) y se promedia la utilidad. Se elige la ruta con el promedio más alto. Es el principio MEU, pero calculado sobre una red compacta en lugar de un árbol enorme. Herramientas como pyAgrum, una biblioteca de Python de código abierto, o GeNIe, una aplicación gratuita para uso académico, dibujan y resuelven diagramas de influencia; en la industria se usan para decisiones médicas, de inversión en petróleo y gas y de mantenimiento de equipos.

> **Laboratorio interactivo: Diagrama de influencia: la ruta de R-1 con riesgo de lluvia**
>
> Mueve la probabilidad de lluvia, cuánto tarda la ruta directa cuando llueve y la aversión al riesgo de R-1. El diagrama resalta la ruta que maximiza la utilidad esperada, las barras comparan el equivalente cierto de cada ruta en minutos y la gráfica de abajo muestra, para cada probabilidad de lluvia, qué ruta gana y dónde está el umbral.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html#12-lab-1

El laboratorio muestra algo que las tablas esconden. Para el agente neutral, las utilidades esperadas son rectas en función de $p$, y la decisión cambia donde se cruzan, en un tercio. Si le das aversión al riesgo, el umbral se corre hacia la izquierda: con $\tau = 10$ basta un 9 % de lluvia para preferir el rodeo, y con $\tau = 5$, menos de un 2 %. Si la directa con lluvia tarda solo 30 minutos, el rodeo pierde casi todo su atractivo. Cambiar la utilidad cambia la conducta racional, la misma lección del capítulo 1, cuando cambiar la medida de desempeño cambiaba la conducta del robot.

## El valor de la información: cuándo vale la pena mirar antes de actuar

Antes de salir, R-1 podría consultar un servicio de pronóstico de corto plazo que dice «lloverá» o «no lloverá» para la próxima hora. Consultarlo cuesta algo: unos segundos de espera, una suscripción. ¿Vale la pena? La teoría de la decisión responde con una cifra, el **valor de la información** (*value of information*), que Ronald Howard formalizó en 1966. Desde aquí, R-1 vuelve a ser neutral al riesgo, para que las cuentas se lean en minutos.

> **Imagínalo así.** Antes de comprar un auto usado puedes pagarle a un mecánico para que lo revise. Si estabas decidido a comprarlo pasara lo que pasara, la revisión no vale nada: no cambiaría lo que haces. Si un mal informe te haría desistir, la revisión vale tanto como el disgusto que te ahorra en los casos en que el auto estaba mal. La información vale porque puede cambiar una decisión, no porque sea interesante.

Empieza por el caso ideal, una información perfecta: un oráculo que dice con certeza si va a llover. Si dice «seco», R-1 toma la directa y tarda 15; si dice «lluvia», toma el rodeo y tarda 25. Antes de consultarlo no sabe qué dirá, pero sabe que dirá «seco» el 80 % de las veces. La utilidad esperada **con** el oráculo es $0{,}8 \cdot (-15) + 0{,}2 \cdot (-25) = -17$. **Sin** el oráculo, la mejor decisión era la directa, con −21. El **valor de la información perfecta** (*value of perfect information*, VPI) es la diferencia: $-17 - (-21) = 4$ minutos. Ninguna información sobre la lluvia, por buena que sea, vale más que eso.

Un pronóstico real se equivoca, y de dos maneras distintas. Su **sensibilidad** (*sensitivity*) es la probabilidad de que diga «lloverá» cuando de verdad llueve; su **especificidad** (*specificity*), la de que diga «no lloverá» cuando el día es seco. Supón un pronóstico con sensibilidad 0,8 y especificidad 0,9. Dice «lloverá» con probabilidad $0{,}2 \cdot 0{,}8 + 0{,}8 \cdot 0{,}1 = 0{,}24$. Si lo dice, la regla de Bayes del capítulo 11 sube la probabilidad de lluvia a $0{,}16 / 0{,}24 \approx 0{,}67$, por encima del umbral, y R-1 toma el rodeo: −25. Si dice «no lloverá», la probabilidad baja a $0{,}04 / 0{,}76 \approx 0{,}05$ y R-1 toma la directa, con utilidad esperada $-15 - 30 \cdot 0{,}05 \approx -16{,}6$. Promediando las dos respuestas: $0{,}24 \cdot (-25) + 0{,}76 \cdot (-16{,}6) \approx -18{,}6$. El pronóstico vale $-18{,}6 - (-21) = 2{,}4$ minutos: si consultarlo cuesta menos que eso, conviene.

*Diagrama: **Mirar antes de actuar.** Arriba, la decisión sin información: R-1 elige la directa y espera −21. Abajo, con pronóstico: ① el pronóstico responde «lloverá» (24 % de las veces) o «no lloverá» (76 %); ② R-1 actualiza la probabilidad de lluvia con la regla de Bayes, a 67 % o a 5 %; ③ elige la mejor ruta para cada caso, el rodeo o la directa; ④ se promedian los dos resultados, −25 y −16,6, pesados por la frecuencia de cada respuesta: −18,6. Arriba a la derecha, el valor del pronóstico, 2,4 minutos, al lado del valor del oráculo perfecto, 4, que es el techo de cualquier información sobre la lluvia.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html#12-diagrama-5))

Hay tres propiedades que conviene recordar, y el laboratorio las muestra todas:

1. **La información nunca vale menos que cero**, en valor esperado: en el peor caso se ignora. (Para un agente que decide bien; a una persona la información puede confundirla.)
2. **Vale cero si no puede cambiar la decisión.** Un pronóstico que acierta el 65 % de las veces, llueva o no, no vale nada para R-1, aunque sea mejor que tirar una moneda.
3. **Es mayor cuando el agente está más indeciso.** Cerca del umbral, donde las dos rutas casi empatan, cualquier pista inclina la balanza; con una probabilidad de lluvia de 0,9, el rodeo gana tan claro que no hace falta preguntar.

> **Laboratorio interactivo: Calculadora del valor de la información: ¿conviene consultar el pronóstico antes de salir?**
>
> Mueve la probabilidad de lluvia, la sensibilidad y la especificidad del pronóstico y lo que cuesta consultarlo. El árbol muestra qué ruta elige R-1 después de cada respuesta, y la lectura compara el valor del pronóstico con el del oráculo perfecto y con su costo. La gráfica dibuja el valor de la información para cada probabilidad de lluvia.
>
> R-1 neutral al riesgo: la directa tarda 15 minutos sin lluvia y 45 con lluvia; el rodeo por los soportales, 25 siempre.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html#12-lab-2

El valor de la información es la base de un agente que **pregunta con criterio**. Un sistema de diagnóstico no pide todos los análisis posibles: pide el que más valor de información tiene en relación con su costo, actualiza y vuelve a calcular. Un robot no enciende todos sus sensores todo el tiempo. Y un agente con modelo de lenguaje que le pregunta algo al usuario antes de actuar, como se ve en el curso [Agentes personales](https://aaramirez.github.io/agentes-personales/temario.html), debería preguntar solo lo que podría cambiar lo que va a hacer.

### Práctica (en la terminal): El valor de la información en el código de ejemplo

Vas a calcular con el proyecto el valor de la información perfecta y el de un pronóstico imperfecto, cambiando la probabilidad de lluvia, el costo de consultar y la calidad del pronóstico. Entra a la carpeta `iacl-ejemplo` de la práctica anterior.

```
# Windows
python -m cap12
python -m cap12 --p-lluvia 0.4 --costo-consulta 1
python -m cap12 --sensibilidad 0.65 --especificidad 0.65

# macOS y Linux
python3 -m cap12
python3 -m cap12 --p-lluvia 0.4 --costo-consulta 1
python3 -m cap12 --sensibilidad 0.65 --especificidad 0.65
```

1. En la primera corrida, busca el valor de la información perfecta, el del pronóstico y la conclusión: por omisión, consultarlo cuesta 3 minutos.
2. En la segunda, con 40 % de lluvia y una consulta de 1 minuto, mira qué ruta se elige sin información y qué cambia en la conclusión.
3. En la tercera, mira la columna `ruta` de la tabla del pronóstico.

**Qué observar:** con los valores del texto, el oráculo vale 4 minutos y el pronóstico 2,4: como consultarlo cuesta 3, no conviene. Con 40 % de lluvia, R-1 ya elige los soportales sin mirar, el pronóstico vale 3,8 minutos y, a 1 minuto la consulta, conviene. Con un pronóstico que acierta el 65 %, las dos respuestas llevan a la misma ruta y su valor es exactamente 0,00: no sirve para nada aunque acierte más de la mitad de las veces.

## Decisiones en secuencia: los procesos de decisión de Markov en una línea

Todo este capítulo trató decisiones de **un solo paso**: R-1 elige una ruta, pasa lo que pasa y se cobra la utilidad. Pero un día de reparto es una secuencia de decisiones, en la que cada una cambia la situación de la siguiente: la batería que queda, los paquetes que faltan, la hora. Cuando las acciones tienen resultados inciertos y se encadenan, el modelo es un **proceso de decisión de Markov** (*Markov decision process*, MDP): estados, acciones, probabilidades de transición $p(s' \mid s, a)$, recompensas y un factor de descuento $\gamma$ que dice cuánto vale el futuro. En lugar de una acción, la solución es una **política**: una regla que dice qué hacer en cada estado, y se calcula con la ecuación de Bellman, que es la utilidad esperada aplicada paso a paso. Está desarrollado a fondo, con un robot de almacén que patina, en [Procesos de decisión de Markov](https://aaramirez.github.io/aprendizaje-por-refuerzo/02-procesos-de-decision-de-markov.html), del curso «Aprendizaje por refuerzo», y si además el agente no ve todo el estado, es un MDP parcialmente observable (POMDP).

*Diagrama: **De una decisión a una secuencia.** A la izquierda, lo que vio este capítulo: un solo nodo de decisión, un nodo de azar y la utilidad al final. A la derecha, el mismo esquema repetido en el tiempo: en cada paso el agente ve un estado, elige una acción, el azar decide el estado siguiente y llega una recompensa. Abajo, la correspondencia: la utilidad esperada de un paso se convierte en el retorno descontado de muchos pasos, y la decisión, en una política. El detalle está en el curso «Aprendizaje por refuerzo».* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html#12-diagrama-6))

El capítulo siguiente toma el otro camino para las secuencias: en lugar de probabilidades y políticas, supone un mundo determinista y describe las acciones por sus precondiciones y efectos, para que un planificador arme el día completo de R-1.

> **Un caso real.** El valor de la información se usa todos los días en la industria del petróleo y el gas, donde la teoría de la decisión nació como disciplina aplicada. Antes de perforar un pozo exploratorio, que cuesta millones, una empresa puede encargar un estudio sísmico que dice, con cierto margen de error, si hay hidrocarburos. Los equipos de análisis de decisiones calculan el valor de ese estudio exactamente como R-1 calculó el del pronóstico: si su valor esperado supera su costo, se encarga; si la decisión de perforar no cambiaría con ningún resultado posible, no. Los mismos cálculos se usan en medicina para decidir qué análisis pedir antes de un tratamiento.

> **En la práctica.** **La regla que quedó en el robot.** Inés no programó en R-1 una regla del tipo «si llueve, toma los soportales». Programó la utilidad, con la aversión al riesgo que acordó con operaciones, y el cálculo de la utilidad esperada para cada ruta candidata. Así, cuando cambia la probabilidad de lluvia, cuando un cliente acepta una franja más holgada o cuando la empresa decide que un atraso duele menos, se cambia un número y el robot ajusta solo su conducta. También dejó escrita la regla del pronóstico: R-1 lo consulta solo cuando su valor de información supera su costo, lo que pasa los días de pronóstico dudoso. El primer día de lluvia fuerte, el jefe de operaciones vio al robot tomar el rodeo sin que nadie se lo dijera y preguntó quién lo había cambiado. Nadie: cambió la probabilidad.

## La idea clave

Para decidir bajo incertidumbre hacen falta dos cosas: probabilidades, que dicen qué puede pasar, y utilidades, que dicen cuánto vale cada resultado. Si las preferencias cumplen los axiomas de von Neumann y Morgenstern, se resumen en una función de utilidad, y la decisión racional es la que **maximiza la utilidad esperada**, no la que apuesta al mejor caso ni al caso más probable. La forma de la utilidad codifica la actitud ante el riesgo: con aversión, un agente paga por eliminar incertidumbre y puede preferir el rodeo seguro a la ruta que es mejor en promedio. Los diagramas de influencia representan decisiones con la misma economía que las redes bayesianas, y el valor de la información dice cuándo conviene mirar antes de actuar: solo cuando lo que se va a ver podría cambiar lo que se va a hacer.

## Pruébate

### Pruébate

- **¿Por qué el agente neutral elige la directa aunque una vez de cada cinco tarde 45 minutos?**
  Respuesta: Porque solo le importa el promedio: la directa tarda en promedio 0,8 · 15 + 0,2 · 45 = 21 minutos, menos que los 25 seguros del rodeo.
- **¿Qué dice el teorema de von Neumann y Morgenstern?**
  Respuesta: Que si las preferencias de un agente entre loterías cumplen completitud, transitividad, continuidad e independencia, existe una función de utilidad tal que el agente prefiere una lotería a otra exactamente cuando su utilidad esperada es mayor.
- **¿Por qué el agente con aversión al riesgo (τ = 10) prefiere el rodeo, si los tiempos y las probabilidades son los mismos?**
  Respuesta: Porque su utilidad castiga mucho más los atrasos largos: los 45 minutos valen −90 y los 15, −4,5, así que la directa tiene utilidad esperada −21,6, peor que los −12,2 del rodeo. Su equivalente cierto es de unos 30,7 minutos, más que los 25 del rodeo.
- **¿Qué significa una flecha que llega a un nodo de decisión en un diagrama de influencia?**
  Respuesta: Que el valor del nodo de origen se conoce en el momento de decidir: es una flecha de información, no de dependencia causal.
- **¿Por qué un pronóstico que acierta el 65 % de las veces no vale nada para R-1?**
  Respuesta: Porque, diga lo que diga, la mejor decisión sigue siendo la directa: ni siquiera cuando dice «lloverá» la probabilidad de lluvia sube por encima del umbral de un tercio (queda en un 32 %). La información solo vale si puede cambiar la decisión.
- **¿Qué tiene de distinto un MDP de las decisiones de este capítulo?**
  Respuesta: Un MDP encadena muchas decisiones: cada acción cambia el estado en que se toma la siguiente, y la solución es una política para todos los estados, no una sola acción.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el axioma de «sustituibilidad» y cómo se relaciona con la paradoja de Allais?
   Pista: busca «paradoja de Allais axioma de independencia ejemplo».
2. ¿Qué es la utilidad multiatributo y cómo se decide cuando hay varios objetivos que no se pueden sumar fácilmente, como tiempo, costo y seguridad?
   Pista: busca «multi-attribute utility theory Keeney Raiffa».
3. ¿Qué es la dominancia estocástica y por qué permite decidir a veces sin conocer la función de utilidad exacta?
   Pista: busca «dominancia estocástica de primer orden».
4. ¿Qué es el coeficiente de aversión al riesgo de Arrow-Pratt y qué mide?
   Pista: busca «Arrow-Pratt absolute risk aversion».
5. ¿Qué es un QALY y por qué los sistemas de salud lo usan como utilidad para decidir qué tratamientos financiar?
   Pista: busca «QALY año de vida ajustado por calidad».

## Para saber más

### Para saber más

- [Normative Theories of Rational Choice: Expected Utility](https://plato.stanford.edu/entries/rationality-normative-utility/) · la entrada de la Enciclopedia de Filosofía de Stanford sobre la utilidad esperada y sus axiomas, en inglés
- [Influence diagram](https://en.wikipedia.org/wiki/Influence_diagram) · la notación de los diagramas de influencia, con ejemplos, en inglés
- [pyAgrum](https://pyagrum.readthedocs.io/) · biblioteca de Python para redes bayesianas y diagramas de influencia, en inglés
- [Artificial Intelligence: A Modern Approach](https://aima.cs.berkeley.edu/) · el libro de Russell y Norvig; su capítulo sobre decisiones simples trata este tema, en inglés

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

---

# La IA clásica dentro de la IA moderna

*La gerencia de Reparto Ejemplo pregunta si no sería más fácil pedirle el plan del día a un modelo de lenguaje. Inés Calderón responde con un experimento: el modelo propone y un verificador clásico decide. Este capítulo cierra el curso mostrando dónde siguen trabajando la búsqueda, la lógica y la planificación, ahora al lado de las redes.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html.

## Del símbolo al dato: qué cambió con el aprendizaje automático

Un lunes, la gerencia de Reparto Ejemplo le reenvió a Inés Calderón un video: alguien le pedía a un asistente de chat «organiza las entregas de hoy» y en segundos recibía una lista ordenada y bien redactada. La pregunta venía debajo: «¿para qué mantenemos un planificador, si esto lo hace solo?». Inés no contestó con una opinión. Preparó un experimento con R-1, el robot de reparto que recorre este curso, y lo presentó el viernes. Este capítulo cuenta ese experimento y, de paso, dónde viven hoy las ideas de los trece capítulos anteriores.

Primero, qué cambió. Durante sus primeras décadas, la inteligencia artificial fue sobre todo **simbólica** (*symbolic AI*): el conocimiento se escribía a mano en reglas, lógica o descripciones de acciones, y la inteligencia salía de buscar y deducir sobre esos símbolos. Desde los años noventa, y con fuerza desde 2012, ganó la tradición **estadística** o **conexionista** (*connectionist*): en lugar de escribir el conocimiento, se lo **aprende de datos**, ajustando millones o miles de millones de parámetros de una red neuronal. El capítulo 1 contó esa historia; los métodos están en [Aprendizaje automático](https://aaramirez.github.io/aprendizaje-estadistico/temario.html) y [Aprendizaje profundo](https://aaramirez.github.io/aprendizaje-profundo/temario.html).

> **Imagínalo así.** Piensa en dos maneras de aprender a cocinar. Una es leer un recetario: cada paso está escrito, puedes señalar por qué se agrega la sal antes que el agua y cambiar una receta tachando una línea. La otra es haber comido en mil casas: no sabrías escribir la receta, pero reconoces al instante si algo está bien sazonado. El recetario es la IA simbólica; el paladar es la estadística. Un buen cocinero usa los dos.

El cambio no fue una moda. Hay tareas en las que nadie sabe escribir las reglas: reconocer una cara, transcribir una voz, traducir un párrafo con todos sus matices. Ahí el dato le ganó al símbolo de manera aplastante. Y el **modelo de lenguaje** (*language model*), una red entrenada para predecir la palabra siguiente sobre enormes cantidades de texto, terminó siendo una especie de sentido común aproximado: sabe que un paquete se recoge antes de entregarse y que una calle en obras no se puede cruzar, sin que nadie lo haya escrito como regla. Cómo se construyen está en [Modelos de IA](https://aaramirez.github.io/modelos-de-ia/temario.html).

Pero el dato no le ganó al símbolo en todo. Una red no garantiza que su respuesta cumpla una restricción, no explica de forma fiable por qué decidió algo y necesita muchos ejemplos de lo que tiene que aprender. Eso es justo lo que la búsqueda, la lógica y la planificación sí dan. La tendencia de los últimos años no es que una tradición reemplace a la otra, sino que trabajen juntas, cada una en lo que hace mejor.

*Diagrama: **Dos tradiciones y lo que trae cada una.** A la izquierda, la IA simbólica: el conocimiento entra escrito (reglas, acciones con precondiciones, restricciones) y sale una respuesta con garantías y con su explicación. A la derecha, la IA estadística: el conocimiento entra como datos y sale un modelo que generaliza a casos nuevos y entiende lenguaje e imágenes, pero sin garantías. En cada fila, quién gana: garantías y explicación para la simbólica; percepción, lenguaje y cobertura para la estadística. Abajo, el punto de encuentro de este capítulo: sistemas donde una parte aprende y propone y la otra busca, deduce o verifica.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html#14-diagrama-1))

## La búsqueda que sobrevivió: AlphaGo, AlphaZero y MCTS guiado por redes

El primer lugar donde se ve esa colaboración es en los juegos, el terreno del capítulo 6. Deep Blue, que venció a Kasparov en 1997, era IA clásica pura: búsqueda alfa-beta muy profunda, hardware especializado y una función de evaluación escrita por expertos en ajedrez. Durante veinte años el go resistió ese enfoque: su tablero de 19 × 19 tiene unas 250 jugadas posibles por turno, frente a unas 35 del ajedrez, y nadie sabía escribir una buena función de evaluación para una posición de go.

AlphaGo, de DeepMind, lo resolvió en 2016 sin abandonar la búsqueda. Usó la **búsqueda de árbol Monte Carlo** (*Monte Carlo tree search*, MCTS) del capítulo 6 y le agregó dos redes neuronales: una **red de política** (*policy network*), que dice qué jugadas parecen prometedoras en una posición, y una **red de valor** (*value network*), que estima quién va ganando sin jugar la partida hasta el final. En marzo de 2016 venció 4 a 1 a Lee Sedol. En 2017, AlphaGo Zero aprendió desde cero, sin partidas humanas, jugando contra sí mismo.

En diciembre de 2017, AlphaZero generalizó la idea a tres juegos con un solo algoritmo. Partiendo de jugadas al azar y sin más conocimiento que las reglas, en menos de 24 horas de entrenamiento alcanzó un nivel sobrehumano en ajedrez, shogi y go, y venció a los campeones de software de cada uno: Stockfish en ajedrez y Elmo en shogi. El dato más revelador del artículo es otro: AlphaZero examinaba unas 80.000 posiciones por segundo en ajedrez, frente a unos 70 millones de Stockfish. Buscaba casi mil veces menos, pero mucho mejor guiado.

*Diagrama: **MCTS guiado por una red, como en AlphaZero.** Arriba, el ciclo de una simulación en cuatro pasos: ① seleccionar, bajando por el árbol con una regla que suma el valor promedio de cada jugada y un bono que pesa la probabilidad que le da la red de política; ② expandir la hoja; ③ evaluar la posición nueva con la red de valor, en lugar de jugar al azar hasta el final como el MCTS del capítulo 6; ④ propagar ese valor hacia la raíz. Abajo, lo que aporta cada parte: la red dice qué mirar y cuánto vale; la búsqueda verifica mirando hacia adelante. La jugada elegida es la más visitada.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html#14-diagrama-2))

Mira con cuidado qué hace cada parte. La red aporta **intuición**: qué jugadas vale la pena mirar y cuánto vale una posición a simple vista. La búsqueda aporta **verificación**: antes de jugar, mira hacia adelante cientos de variantes y descubre si la intuición se equivoca. Durante el entrenamiento, cada jugada de AlphaZero salía de 800 simulaciones de MCTS. Sin la búsqueda, la red sola juega bastante peor; sin la red, la búsqueda no sabría por dónde empezar en un juego tan grande.

El patrón se repite en el ajedrez de hoy, pero al revés: desde 2020, Stockfish combina su búsqueda alfa-beta de siempre con una red neuronal pequeña y rápida que evalúa las posiciones, llamada **NNUE** (*efficiently updatable neural network*, red neuronal actualizable de forma eficiente). Y MuZero, de 2019, fue un paso más allá: aprende también el modelo del juego, es decir, las reglas, y planifica con MCTS sobre ese modelo aprendido. La diferencia entre aprender y planificar, que el curso [Aprendizaje por refuerzo](https://aaramirez.github.io/aprendizaje-por-refuerzo/temario.html) trata a fondo, se vuelve aquí una alianza: el aprendizaje entrena las redes y la búsqueda las usa en cada jugada.

## Agentes con modelos de lenguaje: el bucle percibir-pensar-actuar y la búsqueda sobre razonamientos

El capítulo 2 definió un **agente** (*agent*) como algo que percibe su entorno y actúa sobre él. Un agente con modelo de lenguaje es exactamente eso, con un modelo en el lugar de la función que decide. Un programa, al que los cursos vecinos llaman **arnés** (*harness*), repite un ciclo: le pasa al modelo el objetivo y lo que ha pasado hasta ahora (**percibir**), el modelo responde con un razonamiento corto y la herramienta que quiere usar (**pensar**), el arnés ejecuta esa herramienta y le devuelve el resultado (**actuar**). A esa forma de trabajar se la conoce como **ReAct** (*Reason + Act*, razonar y actuar), por el artículo de 2022 que la popularizó. El bucle en código está en [El bucle del agente](https://aaramirez.github.io/arneses/02-el-bucle.html), del curso «Cómo construir un arnés», y lo que el modelo ve en cada vuelta, explicado sin código, en [Cómo trabaja un agente](https://aaramirez.github.io/agentes-personales/02-como-trabaja.html), de «Agentes personales».

*Diagrama: **El bucle de un agente con modelo de lenguaje.** Tres participantes: el arnés en el centro, el modelo a la izquierda y las herramientas a la derecha (un buscador de rutas, un verificador de planes, una base de datos). ① El arnés le pasa al modelo el objetivo y la historia. ② El modelo responde con un pensamiento corto y una llamada a herramienta. ③ El arnés ejecuta la herramienta y ④ recibe el resultado, que ⑤ vuelve al modelo como una observación nueva. El ciclo se repite hasta que el modelo da una respuesta final o se agota el presupuesto de pasos. A la derecha, el mismo ciclo con los nombres del capítulo 2: percibir, decidir, actuar.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html#14-diagrama-3))

Si lo miras con los ojos del curso, este bucle es un agente que elige una acción por turno sin mirar hacia adelante: un agente **reactivo** con un modelo muy capaz. Y ahí reaparece la idea del capítulo 3: si una sola cadena de decisiones puede equivocarse temprano y no recuperarse, ¿por qué no **buscar** entre varias?

Un modelo de lenguaje que razona «paso a paso» escribe una **cadena de pensamiento** (*chain of thought*): una sola secuencia de pasos intermedios antes de la respuesta, como se explica en [Razonamiento](https://aaramirez.github.io/modelos-de-ia/08-razonamiento.html), del curso «Modelos de IA». Es una búsqueda en profundidad que nunca retrocede. En 2023, Shunyu Yao y sus coautores propusieron el **árbol de pensamientos** (*tree of thoughts*, ToT): tratar cada paso de razonamiento como un nodo de un árbol de búsqueda. El modelo cumple dos papeles. Como **proponente** genera varios pasos siguientes posibles desde cada nodo, que son los sucesores del capítulo 2. Como **evaluador** califica cada nodo nuevo, por ejemplo con «seguro» (ya llegó), «quizá» o «imposible», que funciona como la heurística del capítulo 4. Encima corre un algoritmo de búsqueda de los de siempre: en anchura conservando los *b* mejores nodos de cada nivel (en el fondo, la búsqueda de haz local del capítulo 5) o en profundidad con vuelta atrás.

*Diagrama: **Cadena de pensamiento frente a árbol de pensamientos.** A la izquierda, la cadena: desde el problema (los números 4, 9, 10 y 13, que hay que combinar para llegar a 24) sale un solo paso por nivel; si el primero es malo, todo lo que sigue también. A la derecha, el árbol con anchura b = 2: el proponente ofrece cinco pasos por nodo, el evaluador marca cada uno (quizá o imposible) y solo los dos mejores siguen. Las ramas tachadas son las descartadas. En el nivel 3, la rama 10 − 4 = 6 seguida de 13 − 9 = 4 llega a 6 × 4 = 24.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html#14-diagrama-4))

El problema con que lo probaron es el **juego del 24** (*Game of 24*): dados cuatro números, combinarlos con suma, resta, multiplicación y división para obtener 24. Con 4, 9, 10 y 13, una solución es (10 − 4) × (13 − 9). Parece un pasatiempo, pero es un buen banco de pruebas porque un paso equivocado al principio arruina todo lo demás. En el artículo, GPT-4 con cadena de pensamiento resolvió el 4 % de los problemas; con árbol de pensamientos y búsqueda en anchura, el 74 %. El precio fue pagar muchas más llamadas al modelo por problema.

> **Laboratorio interactivo: Árbol de pensamientos: respuesta directa contra búsqueda en anchura**
>
> Elige los cuatro números y compara las dos formas de responder. En la respuesta directa, el proponente simulado da un solo paso por nivel. En el árbol, propone cinco pasos por nodo, el evaluador los califica y solo sobreviven los b mejores. Mueve la anchura y la fiabilidad del evaluador, y pide otra corrida del proponente para ver otra versión de sus preferencias.
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html#14-lab-1

En el laboratorio hay dos perillas, y cada una enseña algo. La anchura *b* es el viejo trueque entre memoria y completitud de los capítulos 3 y 5: con *b* = 1 el árbol es casi una cadena, con *b* = 5 rara vez se pierde la solución, pero las llamadas al modelo se multiplican. La fiabilidad del evaluador es más interesante: con un evaluador malo, el árbol descarta ramas buenas y conserva malas, igual que A* con una heurística engañosa. Un árbol de pensamientos vale lo que vale su evaluador. Por eso, cuando existe un verificador exacto, como comprobar si el resultado es 24, conviene usarlo en lugar de preguntarle al modelo.

### Práctica (en la terminal): El árbol de pensamientos en el código de ejemplo

Vas a correr la búsqueda sobre pasos de razonamiento del proyecto del curso, con un proponente simulado que no necesita modelos de lenguaje ni claves de API, sobre 20 problemas del juego del 24. Si todavía no lo tienes, descarga y descomprime el proyecto `iacl-ejemplo` (Python 3.11 o más reciente, sin bibliotecas extra; las instrucciones completas están en su `README.md`).

```
# Windows
cd $HOME\Downloads
Invoke-WebRequest https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip -OutFile iacl-ejemplo.zip
Expand-Archive iacl-ejemplo.zip -DestinationPath . -Force
cd iacl-ejemplo
python -m cap14 --detalle 4,9,10,13

# macOS y Linux
cd ~/Downloads
curl -LO https://aaramirez.github.io/inteligencia-artificial/iacl-ejemplo.zip
unzip -o iacl-ejemplo.zip
cd iacl-ejemplo
python3 -m cap14 --detalle 4,9,10,13
```

1. En la primera tabla, compara cuántos de los 20 problemas resuelve la respuesta directa, el árbol con haz 1 y el árbol con haz 5, y cuántas llamadas al modelo hace cada uno.
2. En el detalle de 4, 9, 10 y 13, sigue los pasos de la respuesta directa y los estados que el árbol conserva en cada nivel.
3. Mira la columna «cuenta mal»: el proponente simulado, como un modelo real, a veces se equivoca en una cuenta.

**Qué observar:** la respuesta directa no resuelve ninguno de los 20 problemas con 60 llamadas; el árbol con haz 1 resuelve 6 y con haz 5, 10, a cambio de más de 700 llamadas. Con 4, 9, 10 y 13, la respuesta directa empieza bien (10 − 4 = 6) pero sigue con 6 + 9 = 15 y termina en 195; el árbol conserva varias ramas y llega a 6 × 4 = 24. Un verificador aritmético, que no es un modelo, descarta los pasos con la cuenta mal antes de evaluarlos. Las cifras se repiten en cada corrida porque el proponente usa una semilla fija.

## Planificar con modelos de lenguaje: el modelo propone, el planificador o el verificador comprueba

Volvamos al experimento de Inés. Le pidió a un modelo de lenguaje, con el mapa y las reglas en el pedido, el plan del día de R-1: recoger los paquetes en el depósito, entregarlos en los puntos A a F, no pasar por calles cerradas y recargar antes de quedarse sin batería. Los planes que volvían eran convincentes, ordenados y casi siempre tenían algún error: una entrega de un paquete que el robot todavía no había recogido, un tramo por una calle en obras, una batería que no alcanzaba para el último trayecto.

No es mala suerte. En 2023, Karthik Valmeekam, Subbarao Kambhampati y sus colegas midieron a los modelos de lenguaje en problemas de planificación parecidos a los de las competencias internacionales de planificación, como el mundo de bloques del capítulo 13. El mejor modelo de entonces, GPT-4, generaba planes ejecutables solo en un 12 % de los casos en promedio. Los modelos han mejorado desde entonces, sobre todo los entrenados para razonar, pero el problema de fondo sigue: un modelo de lenguaje produce texto **plausible**, no texto **comprobado**. Un plan de veinte pasos con un error en el paso siete se ve igual de bien que uno correcto.

Hay dos maneras de combinar al modelo con la planificación clásica, y las dos dejan la última palabra a un programa que sí comprueba:

1. **El modelo traduce y el planificador resuelve.** En LLM+P (2023), el modelo convierte la descripción en lenguaje natural del problema en un archivo **PDDL** (*Planning Domain Definition Language*, el lenguaje de definición de dominios de planificación del capítulo 13), un planificador clásico encuentra el plan, correcto y a veces óptimo, y el modelo lo traduce de vuelta. El modelo hace lo que sabe hacer, entender lenguaje; el planificador, lo que sabe hacer, buscar.
2. **El modelo propone y el verificador decide.** En lo que Kambhampati llamó en 2024 **marcos LLM-Modulo** (*LLM-Modulo frameworks*), el modelo genera un plan candidato y un conjunto de **verificadores** (*verifiers*) lo revisan: uno comprueba las precondiciones de cada acción, otro el costo, otro las preferencias del cliente. Si algo falla, el verificador le devuelve al modelo el error concreto («el paso 8, entregar PE, necesita que la carga sea 1 y es 2») y el modelo propone otra versión. El ciclo sigue hasta que el plan pasa o se agota el número de rondas.

*Diagrama: **El modelo propone, el verificador decide.** Tres participantes: el modelo de lenguaje, el verificador de planes y el robot, con el tiempo corriendo hacia abajo. ① El modelo recibe el pedido y propone el plan del día. ② El verificador lo simula paso a paso desde el estado inicial: comprueba las precondiciones de cada acción y aplica sus efectos. ③ Devuelve el primer error como texto concreto, con el número de paso y la precondición que falta. ④ El modelo corrige y vuelve a proponer; el ciclo se repite, en el ejemplo del proyecto, hasta la ronda 4. ⑤ El verificador acepta el plan y ⑥ solo entonces el plan llega al robot. A la derecha, las fases: proponer, verificar y corregir, que se repiten, y ejecutar, que ocurre una sola vez.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html#14-diagrama-5))

El verificador de un plan clásico es sorprendentemente simple, y es la idea central del capítulo 13: si cada acción está descrita por sus **precondiciones** (*preconditions*), lo que debe ser cierto para ejecutarla, y sus **efectos** (*effects*), lo que cambia después, comprobar un plan es recorrerlo paso a paso desde el estado inicial. En cada paso se pregunta si las precondiciones se cumplen en el estado actual y, si se cumplen, se aplican los efectos. Al final, se pregunta si el estado cumple la meta. No hace falta buscar nada: verificar un plan dado cuesta un recorrido lineal, aunque encontrarlo pueda costar una búsqueda enorme. Para PDDL existe un validador público, **VAL**, que hace exactamente esto y que las competencias de planificación usan desde hace dos décadas.

> **Laboratorio interactivo: El modelo propone y el verificador decide**
>
> Elige uno de los planes que «propuso el modelo» para el día de R-1 y mira cómo el verificador lo recorre paso a paso: en verde las acciones cuyas precondiciones se cumplen y en rojo las que fallan, con la precondición que les falta; el primer paso inválido queda recuadrado. Puedes subir, bajar o quitar pasos para arreglarlo a mano, o pedir una ronda de corrección: el proponente simulado recibe el primer error y devuelve otra versión.
>
> Estado inicial: R-1 en el depósito con la batería llena (10 niveles) y los seis paquetes por cargar. Meta: los seis entregados y R-1 de vuelta en el depósito. `Cargar(PC,2)` significa «cargar PC cuando ya lleva 2»; `Mover(F,E,6)`, «ir de F a E con batería 6».
>
> Se usa en la página: https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html#14-lab-2

Inés presentó el experimento con una tabla: de veinte planes pedidos al modelo, los que pasaban el verificador a la primera eran una minoría; con el ciclo de corrección y unas pocas rondas, casi todos terminaban bien, y ninguno llegaba al robot sin pasar por el verificador. La gerencia entendió el punto: el modelo es útil para escribir el plan a partir de un correo de un cliente o para proponer un orden razonable, pero la garantía la da el programa que comprueba. Es la misma separación entre planificar y ejecutar del capítulo [Planificador y ejecutor](https://aaramirez.github.io/arneses/12-planificador-y-ejecutor.html) del curso de arneses, donde el plan es un dato que se valida antes de tocar nada, y de los [validadores](https://aaramirez.github.io/arneses/08-validadores.html) que revisan cada acción antes y después de ejecutarla.

### Práctica (en la terminal): El verificador de planes del código de ejemplo

La misma corrida de la práctica anterior termina con la segunda mitad del capítulo: el proponente simulado escribe el plan del día de R-1 con tres errores típicos y el verificador lo revisa. Si cerraste la terminal, entra a la carpeta `iacl-ejemplo` y vuelve a correrlo.

```
# Windows
python -m cap14

# macOS y Linux
python3 -m cap14
```

1. Busca la lista de errores que metió el proponente y la primera propuesta revisada: ¿qué pasos marca el verificador con `[MAL]` y qué les falta?
2. Sigue las rondas: ¿cuántas necesitó el proponente para que el plan fuera válido?

**Qué observar:** la primera propuesta tiene 8 pasos inválidos, pero solo tres errores de verdad: los demás fallan como consecuencia, porque el estado ya no es el que el plan suponía. El verificador no adivina ni puntúa estilos: dice qué paso falla y qué precondición le falta, por ejemplo `Carga(1)` o «acción desconocida» para un movimiento con una batería que no existe. Con esa crítica concreta, el plan queda válido en la ronda 4.

## Sistemas neurosimbólicos: aprender con redes, razonar con lógica

El nombre que se usa para todo este territorio es **IA neurosimbólica** (*neuro-symbolic AI*): sistemas que combinan una parte neuronal, que aprende de datos, con una parte simbólica, que representa conocimiento y razona con él. No es un método único, sino una familia de arquitecturas, y conviene ordenarlas según quién manda a quién.

En la primera, **la red percibe y la lógica razona**. Una red convierte una imagen o un texto en símbolos (este objeto es un cubo rojo, este correo pide una entrega para el jueves) y un motor lógico razona sobre esos símbolos con reglas escritas. Así funcionan muchos sistemas de visión con reglas encima y, en pequeño, la idea de que un modelo de lenguaje llene los campos de un formulario que luego revisa un motor de reglas.

En la segunda, **la lógica entra en el aprendizaje**. Lenguajes como DeepProbLog (2018) extienden la programación lógica probabilística de modo que algunos hechos los decide una red neuronal, y la red se entrena a través de las reglas: aprende a reconocer dígitos sabiendo solo que la suma de dos imágenes es 8. El conocimiento escrito reemplaza a muchos ejemplos etiquetados.

En la tercera, la que más creció, **la red propone y el sistema simbólico comprueba**. Es el patrón del juego del 24 y del verificador de planes, llevado a la matemática. AlphaGeometry, publicado en la revista Nature en enero de 2024, resuelve problemas de geometría de olimpiada con dos piezas: un motor de deducción simbólica que encadena reglas geométricas, como el encadenamiento hacia adelante del capítulo 8, y un modelo de lenguaje que, cuando el motor se atasca, propone una construcción auxiliar (un punto nuevo, una recta) que abre el camino. Resolvió 25 de 30 problemas de olimpiada, cerca del promedio de un medallista de oro humano. Cada demostración que entrega fue comprobada por el motor simbólico.

*Diagrama: **Tres maneras de juntar redes y símbolos.** Tres columnas. Primera: la red percibe y la lógica razona (una foto o un correo entra a la red, salen hechos simbólicos y un motor de reglas deduce la respuesta). Segunda: la lógica guía el aprendizaje (las reglas forman parte del entrenamiento y la red aprende con menos ejemplos). Tercera: la red propone y el sistema simbólico comprueba, en un ciclo (AlphaGeometry: el modelo sugiere una construcción, el motor deduce y, si no llega, pide otra). Debajo de cada columna, un ejemplo público y lo que aporta cada parte.* ([ver el diagrama](https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html#14-diagrama-6))

La lección se repite en cada ejemplo: la parte simbólica no compite con la red, le da algo que la red no tiene. Una demostración comprobada, un plan que cumple todas las precondiciones, una restricción que se respeta siempre. Y la red le da a la parte simbólica algo que le faltó durante décadas: una manera de salir de la formalización a mano, de leer lenguaje natural y de proponer ideas en espacios demasiado grandes para buscar a ciegas.

## Grafos de conocimiento y reglas al lado de los modelos

El capítulo 10 contó la historia de las redes semánticas y los marcos, y cómo sobrevivieron como **ontologías** y **grafos de conocimiento** (*knowledge graphs*). Hoy esos grafos están en todas partes, aunque no se vean. Un grafo de conocimiento guarda hechos como tripletas sujeto-relación-objeto («R-1 — pertenece a — Reparto Ejemplo», «la entrega C — está en — el cruce (5, 4)»). En 2012, Google presentó su Knowledge Graph con el lema «cosas, no cadenas» (*things, not strings*): las búsquedas empezaron a responder con entidades conectadas y no solo con páginas. Ese mismo año nació Wikidata, el grafo libre que alimenta las fichas de Wikipedia y que cualquiera puede consultar.

Al lado de los modelos de lenguaje, los grafos cumplen un papel muy concreto: dar hechos verificables. Un modelo puede inventar con toda seguridad la fecha de un evento o el dueño de una empresa; un grafo responde con el hecho registrado y su fuente. Las técnicas de **generación aumentada con recuperación** (*retrieval-augmented generation*, RAG) le pasan al modelo, antes de responder, los documentos o las tripletas que hacen falta; cuando lo que se recupera es un subgrafo, el modelo puede seguir relaciones de varios saltos que en un texto suelto estarían dispersas.

### Práctica (en el navegador): Consulta un grafo de conocimiento público

Vas a hacerle una consulta a Wikidata, el grafo de conocimiento libre, en su servicio público de consultas. No necesitas registrarte.

1. Abre [query.wikidata.org](https://query.wikidata.org/).
2. Borra el ejemplo y pega esta consulta, que pide las personas que recibieron el premio Turing y el año:

```
SELECT ?persona ?personaLabel ?anio WHERE {
  ?persona p:P166 ?premio .
  ?premio ps:P166 wd:Q185667 .
  OPTIONAL { ?premio pq:P585 ?fecha . BIND(YEAR(?fecha) AS ?anio) }
  SERVICE wikibase:label { bd:serviceParam wikibase:language "es,en". }
}
ORDER BY ?anio
```

3. Pulsa el botón azul de ejecutar (el triángulo) y mira la tabla. Busca a Marvin Minsky (1969) y John McCarthy (1971), organizadores del encuentro de Dartmouth del capítulo 1; a Allen Newell y Herbert Simon (1975); a Edward Feigenbaum (1994), padre de los sistemas expertos; a Judea Pearl (2011), el de las redes bayesianas, y a Geoffrey Hinton (2018), uno de los pioneros de las redes neuronales.
4. Haz clic en cualquier nombre: se abre la ficha de la entidad, con todas sus tripletas.

**Qué observar:** cada fila sale de seguir dos tripletas del grafo: la persona recibió un premio (`P166`), ese premio es el Turing (`Q185667`) y la declaración tiene una fecha. La respuesta es exacta y cada dato tiene su fuente en la ficha, algo que un modelo de lenguaje no garantiza. El idioma de los nombres depende de lo que esté cargado en Wikidata; algunos aparecerán en inglés.

Las reglas también siguieron su camino. Los motores de reglas de negocio del capítulo 10 son hoy una pieza estándar al lado de los agentes: un **motor de políticas** (*policy engine*) decide, con reglas escritas y auditables, si una acción propuesta por el modelo está permitida. «No se aprueban reembolsos de más de cierto monto sin una persona», «no se envía un correo a un cliente fuera de horario». La regla no se negocia con el modelo ni depende de que lo haya entendido: se aplica siempre. El curso de arneses lo desarrolla en [Reglas y el motor de políticas](https://aaramirez.github.io/arneses/07-reglas-y-politicas.html). Y lo mismo pasa con los resolutores de restricciones del capítulo 7 y los resolutores SAT del capítulo 8: cada vez más, un agente con modelo de lenguaje no intenta armar el horario él mismo, sino que escribe el problema y llama a un resolutor como herramienta.

## Lo que la IA clásica sigue haciendo mejor: garantías, explicaciones y pocos datos

Al final de su presentación, Inés mostró una lista de tres cosas que el planificador de R-1 hacía y que ningún modelo de lenguaje garantizaba. Es una buena manera de cerrar el curso, porque las tres atraviesan todos los capítulos.

La primera son las **garantías**. A* con una heurística admisible encuentra la ruta óptima, siempre (capítulo 4). Alfa-beta devuelve el mismo valor que minimax, siempre (capítulo 6). AC-3 nunca tacha un valor que forme parte de una solución (capítulo 7). Un plan que pasó el verificador cumple todas las precondiciones (capítulo 13). Son propiedades demostradas, no tasas de acierto medidas en un banco de pruebas. Cuando un error cuesta caro, como una dosis, un avión o un frenado, esa diferencia lo es todo.

La segunda son las **explicaciones**. El sistema experto del capítulo 10 responde «¿por qué?» con la cadena de reglas que usó; la red bayesiana del capítulo 11 muestra qué evidencia movió cada probabilidad; el plan muestra qué acción produjo cada condición que la siguiente necesitaba. Un modelo de lenguaje puede escribir una explicación, pero nada garantiza que sea la causa real de su respuesta, como advierte el capítulo de razonamiento de «Modelos de IA».

La tercera son los **pocos datos**. Para planificar el día de R-1 no hicieron falta millones de días de ejemplo: bastó describir el mapa y las acciones. Cuando cambió el mapa, bastó cambiar el archivo. Un sistema que aprende de datos necesita volver a ver ejemplos del mundo nuevo; un sistema que razona sobre una descripción solo necesita la descripción nueva.

La IA clásica también tiene límites, y el curso los mostró: la explosión combinatoria que obliga a buscar con heurísticas, el cuello de botella de escribir el conocimiento a mano que hundió a los sistemas expertos, la fragilidad ante lo que nadie previó en las reglas. Los modelos aprendidos son, en buena medida, la respuesta a esos límites. Por eso la pregunta útil no es cuál de las dos gana, sino qué parte de un problema necesita garantías y qué parte necesita flexibilidad.

> **Un caso real.** Las herramientas de planificación clásica siguen vivas y son públicas. Fast Downward, un planificador de código abierto que lee PDDL, es la base de muchos planificadores de investigación, y varios construidos sobre él ganaron ediciones de la Competencia Internacional de Planificación. Unified Planning, una biblioteca de Python del proyecto europeo AIPlan4EU, ofrece una sola interfaz para describir problemas y llamar a distintos planificadores, y se usa en logística, robótica y manufactura. Y el sitio Planning.Domains tiene un editor de PDDL en el navegador que resuelve problemas en línea. Cuando un equipo conecta un modelo de lenguaje a un planificador, casi siempre es a herramientas como estas.

> **En la práctica.** **La decisión del viernes.** Después del experimento, la gerencia de Reparto Ejemplo no eligió entre el modelo y el planificador: armó un flujo con los dos. Los clientes escriben sus pedidos como quieran, por correo o por chat, y un modelo de lenguaje los convierte en hechos para el planificador: qué paquete, qué punto de entrega, qué franja horaria. El planificador de Inés arma el día, el verificador lo comprueba contra el mapa del día, con sus calles cerradas, y un motor de reglas revisa las políticas de la empresa. Si a media ruta se cierra una calle, R-1 replanifica con el planificador, no con el modelo. El modelo vuelve a aparecer al final, para escribirle a cada cliente un aviso claro de a qué hora llega su paquete. Cada pieza hace lo que sabe hacer, y lo que llega a la calle siempre pasó por algo que lo comprobó.

## La idea clave

Los modelos de lenguaje no reemplazaron a la búsqueda ni a la lógica: las usan como herramientas. Los sistemas que mejor funcionan reparten el trabajo. La red aporta intuición, lenguaje y percepción: qué jugada mirar, qué paso de razonamiento probar, cómo leer el pedido de un cliente. La parte clásica aporta búsqueda, garantías y explicaciones: mira hacia adelante, comprueba las precondiciones de cada acción, respeta las restricciones y dice por qué. AlphaZero guía MCTS con redes; el árbol de pensamientos pone una búsqueda en anchura sobre los pasos de un modelo; LLM+P y LLM-Modulo dejan que el modelo proponga y que un planificador o un verificador decida; AlphaGeometry combina un modelo que sugiere con un motor que deduce. Las ideas de este curso siguen trabajando, ahora dentro de los sistemas modernos.

## Pruébate

### Pruébate

- **¿Qué aportaba la red y qué aportaba la búsqueda en AlphaZero?**
  Respuesta: La red aportaba intuición: qué jugadas parecen prometedoras (política) y cuánto vale una posición (valor). La búsqueda MCTS aportaba verificación: miraba hacia adelante cientos de variantes antes de jugar y corregía a la red cuando se equivocaba.
- **¿Por qué AlphaZero podía jugar mejor que Stockfish examinando casi mil veces menos posiciones?**
  Respuesta: Porque su red guiaba la búsqueda hacia las pocas jugadas prometedoras y evaluaba bien cada posición; Stockfish, en ese momento, buscaba mucho más con una evaluación escrita a mano.
- **¿En qué se diferencia el árbol de pensamientos de una cadena de pensamiento?**
  Respuesta: La cadena es una sola secuencia de pasos, una búsqueda en profundidad que nunca retrocede. El árbol genera varios pasos posibles por nodo, los califica con un evaluador y conserva los mejores (en anchura) o retrocede (en profundidad), como cualquier búsqueda del curso.
- **¿Por qué verificar un plan es mucho más fácil que encontrarlo?**
  Respuesta: Porque verificar es recorrer el plan una vez: en cada paso se comprueban las precondiciones en el estado actual y se aplican los efectos. Encontrarlo exige buscar entre todas las secuencias posibles de acciones.
- **¿Qué diferencia hay entre LLM+P y un marco LLM-Modulo?**
  Respuesta: En LLM+P el modelo solo traduce el problema a PDDL y un planificador clásico lo resuelve. En LLM-Modulo el modelo propone planes y unos verificadores los revisan y le devuelven los errores, en un ciclo, hasta que un plan pasa.
- **Nombra las tres cosas que la IA clásica sigue haciendo mejor, con un ejemplo de cada una.**
  Respuesta: Garantías (A* con heurística admisible encuentra la ruta óptima), explicaciones (un sistema experto muestra la cadena de reglas que usó) y pocos datos (un planificador solo necesita la descripción de las acciones, no millones de ejemplos).

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es Leela Chess Zero y cómo reprodujo una comunidad de voluntarios el método de AlphaZero sin los recursos de DeepMind?
   Pista: busca «Leela Chess Zero distributed training».
2. ¿Qué es el lenguaje Lean y por qué se usa para comprobar demostraciones generadas por modelos?
   Pista: busca «Lean theorem prover AlphaProof».
3. ¿Qué es SPARQL y en qué se parece y se diferencia de SQL?
   Pista: busca «SPARQL vs SQL grafos RDF».
4. ¿Qué es GraphRAG y qué problema intenta resolver frente a la recuperación con fragmentos de texto?
   Pista: busca «GraphRAG Microsoft 2024».
5. ¿Por qué se dice que los modelos entrenados con refuerzo sobre recompensas verificables cambiaron los resultados de los modelos en planificación?
   Pista: busca «PlanBench o1 reasoning models planning».

## Para saber más

### Para saber más

- [Tree of Thoughts: Deliberate Problem Solving with Large Language Models](https://arxiv.org/abs/2305.10601) · el artículo de Yao y otros (2023), con el juego del 24, en inglés
- [LLMs Can't Plan, But Can Help Planning in LLM-Modulo Frameworks](https://arxiv.org/abs/2402.01817) · la propuesta de Kambhampati y otros (2024) de combinar modelos y verificadores, en inglés
- [LLM+P: Empowering Large Language Models with Optimal Planning Proficiency](https://arxiv.org/abs/2304.11477) · el modelo traduce a PDDL y un planificador clásico resuelve (2023), en inglés
- [Mastering Chess and Shogi by Self-Play with a General Reinforcement Learning Algorithm](https://arxiv.org/abs/1712.01815) · el artículo de AlphaZero (2017), en inglés
- [Solving olympiad geometry without human demonstrations](https://www.nature.com/articles/s41586-023-06747-5) · AlphaGeometry en Nature (2024), en inglés
