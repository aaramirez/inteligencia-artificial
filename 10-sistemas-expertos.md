---
titulo: "Redes semánticas, marcos y sistemas expertos"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 10 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/10-sistemas-expertos.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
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
