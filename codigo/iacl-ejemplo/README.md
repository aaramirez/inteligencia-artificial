# iacl-ejemplo

El código de ejemplo del curso **«Inteligencia artificial clásica»** (https://aaramirez.github.io/inteligencia-artificial/). Todo pasa en un solo mundo: **R-1**, el robot autónomo que prueba Reparto Ejemplo (una empresa ficticia), recorre una ciudad cuadriculada, también ficticia. Lo programa Inés Calderón y su rival en los juegos es **Veloz**, el robot de otra empresa.

Cada carpeta implementa los algoritmos de una parte del curso tal como los presentan las referencias clásicas (sobre todo Russell y Norvig, *Artificial Intelligence: A Modern Approach*, 4.ª ed.). Cada `capNN/` es la solución de la práctica de un capítulo. El código es didáctico: prioriza que se lea bien y está comentado en español. **Todas las cifras son deterministas**: las búsquedas generan los sucesores en un orden fijo y todo lo aleatorio usa una semilla fija. Si un capítulo y este README no coinciden, manda este README.

```
iacl-ejemplo/
  README.md          este archivo
  pytest.ini
  mundo/
    ciudad.json      el mapa canónico (lo usan también las figuras y los laboratorios)
    ciudad.py        cargar el mapa, sucesores, costos, cerrar calles, dibujarlo; ciudad_ampliada(n)
    terminal.py      tablas y UTF-8 para la salida de las prácticas
    README.md        el formato del mapa
  busqueda/          anchura, profundidad, costo uniforme, profundidad limitada, profundización iterativa,
                     bidireccional, voraz, A* (con peso), IDA*; contadores de nodos y memoria; 8-puzzle
  local/             ascenso de colinas (con laterales y reinicios), recocido simulado, haz local,
                     algoritmo genético; 8 reinas y ubicación de depósitos
  juegos/            minimax, alfa-beta, corte con evaluación, expectiminimax, MCTS (UCT); el gato
  csp/               vuelta atrás con MRV y LCV, verificación hacia adelante, AC-3, MAC, mínimos conflictos;
                     mapa de Australia, sudoku, n reinas, franjas de entrega
  logica/            lógica proposicional (verificación de modelos, encadenamiento hacia adelante y hacia atrás),
                     el mundo de las obras ocultas, primer orden (unificación, encadenamientos) y ciudad.kb
  expertos/          motor de reglas de producción (memoria de trabajo, resolución de conflictos, factores de
                     certeza, consulta con «por qué» y «cómo»), reglas_r1.txt, marcos con herencia
  bayes/             red bayesiana Lluvia -> Trafico -> Retraso <- Averia; enumeración y muestreo por rechazo
  decisiones/        utilidad esperada, aversión al riesgo, valor de la información
  planificacion/     STRIPS, PDDL simplificado, planificación hacia adelante y hacia atrás, h_max y h_add,
                     mundo de bloques, el día de entregas de R-1 con vigilancia y replanificación
  hoy/               árbol de pensamientos y verificador de planes, con un proponente simulado
                     (sin modelos de lenguaje ni claves de API)
  tests/             61 pruebas (pytest)
  cap01/ ... cap14/  la solución de la práctica de cada capítulo: python -m capNN
```

## Instalación

Necesitas **Python 3.11 o más nuevo**. El proyecto usa **solo la biblioteca estándar**: no hay nada que instalar para correr las prácticas. Descomprime `iacl-ejemplo.zip`, abre una terminal en la carpeta `iacl-ejemplo` y corre los comandos desde ahí. Solo las pruebas necesitan `pytest`; para no tocar tu Python del sistema, instálalo en un entorno virtual.

Windows (PowerShell):

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install pytest
python -m mundo.ciudad
```

Si PowerShell no te deja activar el entorno, corre una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. En la consola clásica (cmd) se activa con `.venv\Scripts\activate.bat`.

macOS y Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pytest
python -m mundo.ciudad
```

Con el entorno activado, `python` es el del entorno en los tres sistemas. Para comprobar que todo funciona:

```
python -m pytest -q
```

Debe terminar con `61 passed` en unos 30 segundos.

## El mapa

```
    0   1   2   3   4   5   6   7   8   9
 0  @-1-.-1-.-X-.-1-.-1-.-1-.-1-.-1-.-1-.
    1   1   1   1   1   1   1   1   1   1
 1  .-1-.-2-.-X-A-2-.-2-.-2-.-2-.-2-B-1-.
    1   2   2   2   2   2   2   2   2   1
 2  .-1-.-2-.-X-.-2-.-2-.-2-.-2-.-2-.-1-.
    1   2   2   2   2   2   2   2   2   1
 3  .-1-.-2-.-2-.-3-.-3-.-3-.-2-.-2-.-1-.
    1   2   2   3   3   3   3   2   2   1
 4  .-1-.-2-.-2-.-3-.-3-C-3-.-2-.-2-.-1-.
    1   2   2   3   3   3   X   X   2   1
 5  .-1-.-2-.-2-.-3-.-3-.-3-.-2-.-2-.-1-R
    1   2   2   3   3   3   3   2   2   1
 6  .-1-D-2-.-2-.-3-.-3-.-3-.-2-.-2-.-X-.
    1   2   2   2   2   2   2   2   2   1
 7  .-1-.-2-.-2-.-2-.-2-.-2-.-2-E-2-.-1-.
    1   2   2   2   2   X   2   2   2   1
 8  .-1-.-2-.-2-.-2-.-2-.-2-.-2-.-2-.-1-.
    1   1   1   1   X   1   1   1   1   1
 9  .-1-.-1-.-1-.-1-F-1-.-1-.-1-.-1-.-1-.
```

10 × 10 cruces; `@` es el depósito `(0, 0)`, `R` la recarga `(9, 5)` y `A`–`F` las entregas. El número entre dos cruces es el costo de la calle en minutos (1 en el borde, 2 en el anillo del medio, 3 en el centro) y `X` es una calle cerrada. El formato está en `mundo/README.md`. Para buscar una ruta suelta: `python -m busqueda --algoritmo a_estrella --hasta E` (o `--todos`).

Las tablas usan punto decimal y un espacio como separador de miles (`18 297`).

---

## Capítulo 01 · Qué es la IA — la medida de desempeño cambia la conducta racional

```
python -m cap01
python -m cap01 --hasta C
```

**Qué hace.** El mismo robot elige la ruta del depósito a cada entrega con tres medidas de desempeño: **cuadras** (menos calles), **minutos** (menos tiempo) y **seguridad** (minutos, pero cada calle del centro cuenta 10 más). Muestra `cuadras / minutos / calles del centro` de cada ruta elegida y, con `--hasta`, las dibuja.

**Salida esperada (resumen).**

| entrega | cuadras | minutos | seguridad |
|---|---|---|---|
| C | 9 / 18 / 3 | 9 / 15 / 2 | 11 / 19 / 1 |
| E | 14 / 30 / 5 | 18 / 19 / 0 | 18 / 19 / 0 |
| B | 13 / 23 / 0 | 15 / 19 / 0 | 15 / 19 / 0 |

**Qué observar:** ninguna ruta es «la inteligente» en abstracto. Con la medida «cuadras», R-1 llega a E en 14 calles pero tarda 30 minutos; con «minutos» usa 18 calles y tarda 19. A C no se llega sin entrar al centro, pero la medida «seguridad» lo reduce a una sola calle central a cambio de 4 minutos más.

## Capítulo 02 · Agentes y entornos — el tamaño del espacio de estados

```
python -m cap02
python -m cap02 --profundidad 14
```

**Qué hace.** Cuenta, desde el depósito, los nodos del **árbol** de búsqueda en cada profundidad (caminos que pueden repetir cruces) contra los **estados** distintos (cruces). Después recorre en anchura todo el espacio del 8-puzzle desde la meta.

**Salida esperada (resumen).** A profundidad 12, el árbol ya tiene **1 129 276** nodos y solo hay **73** cruces distintos alcanzables (la ciudad tiene 100). El 8-puzzle tiene **181 440** estados alcanzables (9!/2), y solo **2** están a la distancia máxima de **31** movimientos. La búsqueda tarda menos de un segundo.

**Qué observar:** el árbol crece unas 3,5 veces por nivel aunque el mundo sea chico. Por eso las búsquedas de los capítulos siguientes guardan los estados ya alcanzados. La mitad de las permutaciones del 8-puzzle no se puede alcanzar nunca.

## Capítulo 03 · Búsqueda no informada — cuántos nodos expande cada estrategia

```
python -m cap03
python -m cap03 --hasta E --dibujar anchura
python -m cap03 --tamanos 10,20,40
```

**Qué hace.** Busca la ruta del depósito a cada entrega con anchura, profundidad, costo uniforme, profundización iterativa y bidireccional (costo uniforme desde los dos extremos). Después repite la búsqueda hacia E en ciudades ampliadas de n × n, que siguen la misma regla de costos pero no tienen calles cerradas. `--dibujar` muestra en qué turno se expandió cada cruce. La profundización iterativa se abandona al pasar de 300 000 expansiones. Tarda unos 5 s.

**Salida esperada (resumen).**

| depósito → C | costo | calles | expandidos | memoria |
|---|---|---|---|---|
| anchura | 18 | 9 | 28 | 36 |
| profundidad | 71 | 45 | 45 | 85 |
| costo uniforme | 15 | 9 | 52 | 63 |
| prof. iterativa | 18 | 9 | 637 | 12 |
| bidireccional | 15 | 9 | 33 | 51 |

Hacia E, la profundización iterativa expande 46 558 nodos. En la ciudad de 30 × 30, costo uniforme expande 880 nodos y la bidireccional 696; la profundización iterativa pasa del tope y se abandona.

**Qué observar:** anchura encuentra la ruta con menos calles (18 min), costo uniforme la más barata (15 min) y profundidad una cualquiera (71 min, 45 calles). La profundización iterativa guarda casi nada (12 nodos) pero repite muchísimo trabajo. La bidireccional halla el mismo óptimo que costo uniforme con menos expansiones.

## Capítulo 04 · Búsqueda informada — comparar heurísticas

```
python -m cap04
python -m cap04 --instancias 50 --semilla 7
```

**Qué hace.** (1) Compara costo uniforme, voraz, A* e IDA* en la ciudad, con la distancia Manhattan como heurística (admisible porque ninguna calle cuesta menos de 1). (2) Corre A* con f = g + w·h para pesos de 0 a 5 hacia E. (3) En el 8-puzzle compara A* con h1 (fichas fuera de lugar) y con h2 (distancia Manhattan): para cada profundidad toma 20 instancias con esa profundidad exacta de solución, elegidas con semilla 0, y calcula el factor de ramificación efectivo b* con los nodos generados.

**Salida esperada (resumen).** Hacia E: costo uniforme cuesta 19 y expande 79 nodos; voraz cuesta 32 y expande 17; A* cuesta 19 y expande 53. Con el peso:

| w | 0 | 0.5 | 1 | 1.5 | 2 | 3 | 5 |
|---|---|---|---|---|---|---|---|
| costo | 19 | 19 | 19 | 20 | 25 | 25 | 30 |
| expandidos | 79 | 64 | 53 | 35 | 18 | 17 | 18 |

8-puzzle, promedio de nodos expandidos:

| profundidad | 8 | 12 | 16 | 20 |
|---|---|---|---|---|
| A* con h1 | 17.3 | 93.0 | 602.5 | 3258.2 |
| A* con h2 | 11.3 | 29.2 | 130.4 | 383.4 |
| b* h1 / h2 | 1.41 / 1.32 | 1.44 / 1.28 | 1.48 / 1.32 | 1.49 / 1.32 |

**Qué observar:** con w ≤ 1, A* nunca pierde el óptimo. Con w > 1 expande menos, pero la ruta empeora. h2 domina a h1 (nunca es menor), y a profundidad 20 le ahorra a A* más del 88 % del trabajo.

## Capítulo 05 · Búsqueda local — recocido simulado en las 8 reinas

```
python -m cap05
python -m cap05 --temperatura 3 --enfriamiento 0.99
```

**Qué hace.** (1) Corre el ascenso de colinas por la máxima pendiente en 1000 tableros al azar, sin movimientos laterales y con hasta 100, y además con reinicios aleatorios. (2) Corre el recocido simulado con varias combinaciones de temperatura inicial y enfriamiento (`T ← T · enfriamiento`), 100 corridas por fila. (3) Prueba el haz local. (4) Ubica dos depósitos en la ciudad con un algoritmo genético y compara el resultado con el óptimo exacto. Tarda unos 9 s.

**Salida esperada (resumen).**

- Ascenso de colinas: **13.7 %** de éxito (4.1 pasos cuando resuelve, 3.1 cuando se atasca); con 100 laterales, **95 %**; con reinicios, 6.1 reinicios en promedio.
- Recocido simulado, % que resuelve:

| T0, enfriamiento | 2, 0.999 | 2, 0.995 | 0.5, 0.995 | 5, 0.995 | 2, 0.99 | 2, 0.95 | 2, 0.9 |
|---|---|---|---|---|---|---|---|
| resuelve | 100 % | 86 % | 84 % | 75 % | 67 % | 18 % | 5 % |

- Depósitos: el óptimo es **(5, 0) y (4, 9)**, con costo **29**. El genético llega a 29 o 30; un solo ascenso de colinas, a 29, 37 o 40 según dónde empiece.

**Qué observar:** el ascenso de colinas se atasca en 86 de cada 100 tableros. Russell y Norvig dan cifras parecidas: 14 %, 4 y 3 pasos, y 94 % con laterales. Enfriar despacio aumenta el éxito del recocido, a cambio de muchos más pasos; enfriar rápido lo convierte en un ascenso de colinas que se atasca.

## Capítulo 06 · Juegos — el gato contra alfa-beta

```
python -m cap06
python -m cap06 --jugar
python -m cap06 --jugar --profundidad 2
python -m juegos --o --mcts 200
```

**Qué hace.** Cuenta los nodos que mira cada algoritmo en el árbol completo del gato, resuelve el árbol de la figura clásica y uno con azar, juega partidas automáticas entre R-1 y Veloz con distintas profundidades y muestra las visitas de MCTS. Con `--jugar`, juegas tú contra Veloz: escribes el número de casilla, de 1 a 9.

**Salida esperada (resumen).**

| algoritmo | valor | nodos | hojas |
|---|---|---|---|
| minimax | 0 | 549 946 | 255 168 |
| alfa-beta (casillas en orden) | 0 | 18 297 | 7 330 |
| alfa-beta (centro, esquinas, bordes) | 0 | 7 275 | 2 893 |

El árbol `[[3, 12, 8], [2, 4, 6], [14, 5, 2]]` vale 3 y alfa-beta no mira las hojas 4 ni 6. El árbol con azar vale 2.7. Si los dos juegan completo, empatan; si R-1 mira una sola jugada y Veloz juega completo, gana Veloz. Con 10 000 simulaciones, MCTS elige el centro (5 153 visitas).

**Qué observar:** el valor 0 significa que, con juego perfecto, el gato es empate. Alfa-beta da el mismo valor que minimax mirando 30 veces menos nodos, y 75 veces menos si prueba primero el centro. Contra Veloz con búsqueda completa no puedes ganar; con `--profundidad 1` sí.

## Capítulo 07 · Restricciones — el sudoku con y sin AC-3

```
python -m cap07
python -m cap07 --lento
```

**Qué hace.** Para un sudoku fácil y uno difícil (`grid1` y `grid2` del ensayo de Peter Norvig), mira qué deja AC-3 por sí solo y cuántas asignaciones y retrocesos necesita la vuelta atrás con cada combinación de heurística (en orden o MRV) e inferencia (ninguna, verificación hacia adelante, MAC). Una corrida se abandona a las 50 000 asignaciones; con `--lento` se deja terminar la vuelta atrás sin ayuda en el sudoku fácil (unos 25 s). Después colorea el mapa de Australia, asigna las franjas de entrega de R-1 y corre mínimos conflictos. Tarda unos 13 s.

**Salida esperada (resumen).**

| vuelta atrás con | fácil (asign. / retrocesos) | difícil (asign. / retrocesos) |
|---|---|---|
| en orden, sin inferencia | > 50 000 (con `--lento`: 997 550 / 997 469) | > 50 000 |
| en orden, tras AC-3 | 81 / 0 | > 50 000 |
| en orden + verificación hacia adelante | 489 / 408 | > 50 000 |
| MRV + verificación hacia adelante | 81 / 0 | 2 107 / 2 026 |
| MRV + MAC | 81 / 0 | 1 096 / 1 015 |

AC-3 solo **resuelve el sudoku fácil** (de 32 casillas dadas pasa a 81). En el difícil no fija ninguna casilla nueva. Franjas: A 09-10, B 09-10, C 10-11, D 12-13, E 11-12, F 12-13.

**Qué observar:** propagar antes de buscar convierte casi un millón de asignaciones en ninguna búsqueda. En el sudoku difícil, lo que más pesa es elegir primero la variable más restringida (MRV); MAC la ayuda a la mitad de los retrocesos.

## Capítulo 08 · Agentes lógicos — deducir los cruces seguros

```
python -m cap08
python -m cap08 --obras "2,1;1,3;3,3"
python -m cap08 --pregunta LlevarCubierta
```

**Qué hace.** Plantea el mundo de las obras ocultas, una variante de la esquina noroeste de la ciudad (4 × 4 cruces): R-1 percibe una vibración cuando un cruce vecino tiene obra. En cada cruce le *dice* a su base de conocimiento lo que percibe y le *pregunta*, por verificación de modelos, qué cruces son seguros. Después corre el encadenamiento hacia adelante y hacia atrás sobre cláusulas de Horn para la pregunta «¿puede salir R-1?».

**Salida esperada (resumen).** R-1 visita 8 cruces, deduce las dos obras, en (1, 3) y en (2, 1), y deja 6 cruces sin clasificar. Revisa 29 modelos en total.

```
S S S ?
S S O ?
S S ? ?
S O ? ?
```

Hacia adelante, el encadenamiento dispara 6 reglas, entre ellas una que no hacía falta (`Llueve => LlevarCubierta`). Hacia atrás, solo recorre las reglas que llevan a `PuedeSalir`.

**Qué observar:** el agente no tiene programado ningún caso: deduce. Se detiene cuando ya no puede *probar* que otro cruce es seguro, aunque los cruces sin clasificar no tengan obra.

## Capítulo 09 · Primer orden — reglas sobre la ciudad

```
python -m cap09
python -m cap09 --pregunta "Llega(D, ?z)" --pregunta "Entregable(P4)"
```

**Qué hace.** Unifica cuatro pares de expresiones y muestra la traza de cada una. Después aplica el encadenamiento hacia adelante a `logica/ciudad.kb`, ronda por ronda, y contesta preguntas con variables por encadenamiento hacia atrás. Puedes copiar `ciudad.kb`, editarlo y pasarlo con `--kb`.

**Salida esperada (resumen).** `Conoce(Ines, ?x)` con `Conoce(?y, Madre(?y))` da `{?x/Madre(Ines), ?y/Ines}`. `Tramo(?x, ?x)` con `Tramo(A, B)` falla por constantes distintas, y `Llega(?x, F(?x))` con `Llega(?y, ?y)` falla por la prueba de ocurrencia. La base parte de 29 hechos y 7 reglas y llega al punto fijo en 6 rondas, con 135 hechos. Son entregables P1, P2 y P3; P4 no, porque su destino no está en el mapa. Son prioritarios P1 y P3.

**Qué observar:** P2 es entregable aunque el tramo C-E esté cerrado, porque la regla recursiva `Llega` encuentra el camino por la recarga. Una sola regla vale para cualquier paquete y cualquier lugar.

## Capítulo 10 · Sistemas expertos — diagnosticar y pedir el «por qué»

```
python -m cap10
python -m cap10 --interactivo
python -m cap10 --respuestas "no_avanza=s,luz_bateria_roja=s,gps_sin_senal=s"
python -m cap10 --red
```

**Qué hace.** Hace una consulta hacia atrás, al estilo de MYCIN, sobre `expertos/reglas_r1.txt`: cada pregunta va con su «por qué», es decir, la regla que está probando. Al final da los diagnósticos con su factor de certeza y el «cómo» se llegó a cada uno. Después corre el ciclo reconocer-actuar hacia adelante con las cuatro estrategias de resolución de conflictos. En `--interactivo`, contesta `s`, `n` o `por qué`. `--red` muestra los marcos con herencia y excepciones.

**Salida esperada (resumen).** Con las respuestas del ejemplo (no avanza, la luz de batería no está roja, las ruedas están trabadas, el GPS no tiene señal), los diagnósticos son `diagnostico_enviar_tecnico` con 0.72 y `diagnostico_recalibrar_gps` con 0.56. Hacia adelante, con los hechos `no_avanza, luz_bateria_roja, gps_sin_senal, se_pierde_en_el_centro`:

| estrategia | reglas disparadas | diagnóstico (FC) |
|---|---|---|
| orden | R1 R3 R4 R6 | llevar_a_recarga (0.90) |
| prioridad | R1 R6 | llevar_a_recarga (0.90) |
| especificidad | R1 R3 R11 | llevar_a_recarga_en_grua (0.63) |
| reciente | R4 R8 | recalibrar_gps (0.40) |

**Qué observar:** con los mismos hechos y las mismas reglas, la estrategia de resolución de conflictos cambia la conclusión. Dos reglas que apoyan el mismo hecho combinan sus factores de certeza: 0.7 y 0.5 dan 0.85. El sistema siempre puede explicar cómo llegó a cada conclusión.

## Capítulo 11 · Redes bayesianas — consultar la red del retraso

```
python -m cap11
python -m cap11 --evidencia "Retraso=si,Averia=no"
```

**Qué hace.** Calcula P(variable = sí | evidencia) para las cuatro variables, por enumeración exacta, con una secuencia de evidencias. Después estima P(Avería | Retraso) por muestreo por rechazo, con 100 a 100 000 muestras y semilla 0.

**Salida esperada (resumen).**

| evidencia | Lluvia | Tráfico | Avería | Retraso |
|---|---|---|---|---|
| ninguna | 0.2000 | 0.3000 | 0.0500 | 0.2500 |
| Retraso | 0.3680 | 0.7410 | 0.1830 | 1 |
| Retraso, Lluvia | 1 | 0.9397 | 0.1016 | 1 |
| Retraso, no Lluvia | 0 | 0.6253 | 0.2304 | 1 |

Con 10 000 muestras se aceptan 2 547 y la estimación es 0.1853, frente a 0.1830 exacto.

**Qué observar:** explicar descartando. Ver el retraso sube la sospecha de avería de 0.05 a 0.183; saber además que llueve la baja a 0.102, porque la lluvia ya explica el retraso. El muestreo por rechazo descarta tres de cada cuatro muestras.

## Capítulo 12 · Decisiones — calcular el valor de la información

```
python -m cap12
python -m cap12 --p-lluvia 0.4 --costo-consulta 1
```

**Qué hace.** R-1 elige entre dos rutas a C: la **directa** (15 min sin lluvia, 45 con lluvia) y la de los **soportales** (25 min siempre), con P(lluvia) = 0.2, la misma de la red bayesiana. El programa calcula la utilidad esperada con actitud neutral, u(t) = −t, y con aversión al riesgo, u(t) = −exp(t/10). Después calcula el valor de la información perfecta, el de un pronóstico con sensibilidad 0.8 y especificidad 0.9, y el umbral de decisión.

**Salida esperada (resumen).** Con actitud neutral elige la directa (21 min esperados, contra 25); con aversión al riesgo elige los soportales. La información perfecta vale **4 min**. El pronóstico vale **2.4 min**: si dice lluvia (P = 0.24, P(lluvia | pronóstico) = 0.667), conviene ir por los soportales; si dice seco, por la directa. Como consultarlo cuesta 3 min, no conviene. El umbral es P(lluvia) = 1/3 (0.09 con aversión al riesgo).

**Qué observar:** la información vale solo si puede cambiar la decisión, y un pronóstico imperfecto vale menos que la certeza. La aversión al riesgo cambia la elección aunque los minutos esperados sean los mismos.

## Capítulo 13 · Planificación — el día de entregas y la replanificación

```
python -m cap13
python -m cap13 --cerrar-en 2 --despues-de 3
python -m cap13 --sin-cierre
```

**Qué hace.** Arma con acciones STRIPS el día de R-1: Mover, Cargar, Entregar y Recargar. Los lugares son el depósito, las entregas A–F y la recarga, y moverse cuesta los minutos de la ruta más barata en el mapa. La batería tiene 10 niveles de 5 minutos de marcha, R-1 lleva como mucho 3 paquetes y solo se recarga en R. El plan óptimo sale de un A* hacia adelante. Después ejecuta el plan calle por calle, vigilando la calle siguiente. Durante el tercer movimiento, tras recorrer una calle, se cierra la que R-1 tiene adelante; R-1 replanifica desde el cruce donde está. Por último compara los planificadores en el mundo de bloques (anomalía de Sussman). Tarda unos 4 s.

**Salida esperada (resumen).** El plan tiene 24 acciones y cuesta **128 minutos**, con dos recargas. A* expande 38 478 estados de 500 acciones aterrizadas. Primero va a D, F y E y recarga; después vuelve al depósito por A, B y C. El cierre cae en la calle **(5, 9)-(6, 9)** mientras R-1 va de F a E. R-1 replanifica desde (5, 9), con batería 5, y el día termina en **132 minutos**. En el mundo de bloques, todos los planificadores hallan las 3 acciones `BajarAMesa(C,A) Mover(B,Mesa,C) Mover(A,Mesa,B)`:

| planificador | expandidos | generados |
|---|---|---|
| adelante, anchura | 10 | 28 |
| adelante, A* sin heurística | 15 | 42 |
| adelante, A* + metas que faltan | 6 | 20 |
| adelante, A* + h_max | 4 | 16 |
| adelante, A* + h_add | 3 | 13 |
| atrás, regresión en anchura | 16 | 94 |

**Qué observar:** el mismo planificador sirve para los bloques y para las entregas, porque solo mira precondiciones y efectos. La replanificación usa el mismo planificador con otro estado inicial («Aqui») y con el mapa actualizado. Las heurísticas del problema relajado, que ignora las listas de borrar, guían sin saber nada del dominio.

## Capítulo 14 · La IA clásica hoy — el árbol de pensamientos con un proponente simulado

```
python -m cap14
python -m cap14 --detalle 4,9,10,13
python -m cap14 --problemas 50 --semilla 3
```

**Qué hace.** Plantea el juego del 24 (la tarea del artículo del árbol de pensamientos): llegar a 24 con cuatro números. Un **modelo simulado**, sin ningún modelo de lenguaje, hace dos papeles. Como **proponente** sugiere pasos («pensamientos») y a veces se equivoca en la cuenta. Como **evaluador** califica cada estado como seguro, quizá o imposible, y también se equivoca a veces. El programa compara la respuesta directa (un pensamiento tras otro) con la búsqueda en anchura sobre pensamientos con haz 1 y haz 5. Después, el proponente escribe un plan del día de R-1 con tres errores típicos; el verificador STRIPS marca cada paso inválido y el proponente corrige ronda por ronda.

**Salida esperada (resumen).** De 20 problemas con semilla 0, la respuesta directa resuelve **0**, el árbol con haz 1 resuelve **6** y con haz 5, **10**. Con haz 5, el verificador aritmético descarta 135 pensamientos con la cuenta mal y el evaluador poda 485 estados. El plan con errores tiene 8 pasos inválidos en la primera ronda y queda válido en la **ronda 4**.

**Qué observar:** el modelo propone y la búsqueda decide qué ramas seguir. Sin evaluación ni vuelta atrás, una cadena de pasos casi nunca llega a 24. El verificador no confía en lo que dice el proponente: comprueba cada paso contra las precondiciones y señala exactamente qué falta.

## Pruebas

```
python -m pytest -q
```

Las 61 pruebas fijan las cifras de este README (si cambias el mapa o un algoritmo, las pruebas te dicen qué cifra se movió) y corren cada solución `capNN` de punta a punta.
