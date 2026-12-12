---
titulo: "Utilidades y decisiones"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 12 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/12-decisiones.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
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
