---
titulo: "Agentes basados en conocimiento y lógica proposicional"
curso: "Inteligencia artificial clásica"
posicion: "Capítulo 08 de 14"
url: https://aaramirez.github.io/inteligencia-artificial/08-agentes-logicos.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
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
