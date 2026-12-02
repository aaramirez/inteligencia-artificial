# El mapa canónico de la ciudad de R-1

`ciudad.json` es **el** mapa del curso «Inteligencia artificial clásica». Lo usan tal cual el código de ejemplo, las figuras, los laboratorios y las prácticas. Si un capítulo necesita una variante (más grande, con una calle que se cierra a mitad del día), la deriva de este mapa y lo dice. `generar.py` del curso lo publica en `https://aaramirez.github.io/inteligencia-artificial/mundo/ciudad.json`.

## El dibujo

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

`@` es el depósito, `R` la recarga y `A` a `F` las entregas. El número entre dos cruces es el costo de esa calle; `X` es una calle cerrada. Se dibuja con `python -m mundo.ciudad --resumen`.

## Los datos

| Dato | Valor |
|---|---|
| Cuadrícula | 10 × 10 cruces, 180 calles de doble sentido entre cruces vecinos (172 abiertas, 8 cerradas) |
| Coordenadas | `[x, y]`, enteras: `x` es la columna, de 0 (oeste) a 9 (este); `y` es la fila, de 0 (norte) a 9 (sur). El norte está arriba en el dibujo |
| Depósito | `[0, 0]`, la esquina noroeste |
| Recarga | `[9, 5]`, sobre la avenida del borde este |
| Entregas | A `[3, 1]`, B `[8, 1]`, C `[5, 4]`, D `[1, 6]`, E `[7, 7]`, F `[4, 9]` |
| Calles cerradas | `[2,0]-[3,0]`, `[2,1]-[3,1]`, `[2,2]-[3,2]` (una obra que separa el depósito de A), `[6,4]-[6,5]`, `[7,4]-[7,5]` (junto a C), `[5,7]-[5,8]`, `[4,8]-[4,9]` (junto a F), `[8,6]-[9,6]` (junto a la recarga) |
| Costos | enteros, en minutos: **1** en el anillo exterior, **2** en el anillo del medio, **3** en el centro (las calles entre los cruces 3 a 6 de cada eje) |

La regla de los costos (función `costo_por_zona` de `ciudad.py`) mira el punto medio de la calle y su distancia de Chebyshev al centro `(4,5; 4,5)`: hasta 1,5 cuesta 3, hasta 3,5 cuesta 2 y más lejos cuesta 1. Como ninguna calle cuesta menos de 1, la distancia Manhattan entre dos cruces nunca sobrestima el costo real: es una heurística admisible y consistente para A*.

## El formato de `ciudad.json`

```json
{
  "nombre": "Ciudad de R-1 (mapa canónico)",
  "descripcion": "...",
  "ancho": 10,
  "alto": 10,
  "deposito": [0, 0],
  "recarga": [9, 5],
  "entregas": {"A": [3, 1], "B": [8, 1], "C": [5, 4], "D": [1, 6], "E": [7, 7], "F": [4, 9]},
  "calles": [
    {"de": [0, 0], "a": [1, 0], "costo": 1, "cerrada": false},
    ...
  ]
}
```

- `calles` trae **las 180 calles**, cada una una sola vez (de doble sentido), con `de` menor que `a` en orden de tupla `(x, y)`. Las cerradas siguen en la lista con `"cerrada": true` y conservan su costo, para poder dibujarlas o volver a abrirlas.
- Una calle une siempre dos cruces vecinos: misma fila y columnas contiguas, o misma columna y filas contiguas.
- Todos los valores son enteros, así que el mapa se dibuja directo en una cuadrícula de SVG o de `<canvas>`: el cruce `[x, y]` va en `(margen + x·paso, margen + y·paso)`.

## Desde Python

```python
from mundo.ciudad import Ciudad
c = Ciudad.cargar()
c.sucesores((0, 0))      # [('este', (1, 0), 1), ('sur', (0, 1), 1)]  orden fijo: norte, este, sur, oeste
c.costo((4, 4), (5, 4))  # 3
c2 = c.cerrar((1, 0), (2, 0))   # copia con otra calle cerrada; el original no cambia
print(c.dibujar(ruta=[(0, 0), (1, 0), (2, 0)]))
```

`ciudad_ampliada(n)` arma la variante de `n × n` cruces con la misma regla de costos, sin calles cerradas y con el depósito, la recarga y las entregas escalados: la usa el capítulo de búsqueda no informada para medir cómo crecen el tiempo y la memoria.

## Desde un laboratorio (JavaScript)

```js
const mapa = await (await fetch("mundo/ciudad.json")).json();  // o una copia incrustada con los mismos valores
const abiertas = mapa.calles.filter(c => !c.cerrada);
```
