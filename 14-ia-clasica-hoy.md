---
titulo: "La IA clásica dentro de la IA moderna"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 14 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/14-ia-clasica-hoy.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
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
