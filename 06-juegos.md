---
titulo: "Juegos y búsqueda adversaria"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 06 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/06-juegos.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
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
