# Actividad 1. Subsecuencia común más larga (LCS)

Tres versiones del cálculo de la LCS de dos cadenas, en Python 3 sin librerías externas. Cada una está en su propio archivo:

- `recursiva.py` (`lcs_recursiva`): versión A, recursiva directa sin memoización.
- `hirschberg.py` (`lcs_hirschberg`): versión B, divide y conquista de Hirschberg.
- `tabular.py` (`lcs_tabular`): versión C, programación dinámica tabular.

`main.py` importa las tres y las ejecuta sobre dos cadenas. Las tres devuelven la subsecuencia, no solo su longitud.

## Cómo ejecutarlo

Requisitos: Python 3.8 o superior y `make`. Las gráficas necesitan `matplotlib` (`pip install matplotlib`); sin él se generan solo las tablas.

```
make
```

Ese único comando lanza las pruebas, el conteo de operaciones, los experimentos y las gráficas. Los experimentos tardan unos minutos porque la versión A llega al límite de 60 s en los tamaños mayores.

Otros objetivos:

```
make test                          # solo las pruebas
make conteo                        # cuenta llamadas y celdas y las compara con la teoría
make experimentos                  # solo las mediciones -> resultados/resultados.csv
make graficas                      # tablas y gráficas a partir del CSV
make ejemplo A=ABCBDAB B=BDCABA    # prueba rápida con dos cadenas propias (llama a main.py)
```

Sin `make`, para probar las tres versiones con dos cadenas: `cd src && python3 main.py ABCBDAB BDCABA`

Y para lanzarlo todo: `cd src && python3 test_lcs.py && python3 experimentos.py ../resultados/resultados.csv && python3 graficas.py ../resultados/resultados.csv ../resultados`

## Estructura

```
src/main.py          programa principal, llama a las tres versiones
src/recursiva.py     versión A, recursiva directa
src/hirschberg.py    versión B, divide y conquista de Hirschberg
src/tabular.py       versión C, programación dinámica tabular
src/test_lcs.py      juego de pruebas
src/conteo.py        validación empírica contando llamadas y celdas
src/experimentos.py  mediciones de tiempo de CPU y memoria máxima
src/graficas.py      tablas en Markdown y gráficas PNG
resultados/          CSV, tablas y gráficas generadas
```

## Metodología resumida

- Cadenas aleatorias sobre el alfabeto {A, C, G, T}, semilla fija 2026, así los resultados se pueden repetir.
- Tiempo: time.process_time(), mediana de 3 medidas. Los casos rápidos se repiten hasta sumar 0,2 s y se divide entre las vueltas, porque en Windows el reloj avanza de 15,6 en 15,6 ms..
- Memoria: pico de `tracemalloc` en una ejecución aparte.
- La versión A tiene un límite de 60 s por ejecución.
