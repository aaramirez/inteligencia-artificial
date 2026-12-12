---
titulo: "Tabla de contenido"
curso: "Inteligencia artificial clásica"
url: https://aaramirez.github.io/inteligencia-artificial/temario.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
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
