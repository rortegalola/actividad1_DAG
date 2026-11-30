PY ?= python3

# "make" ejecuta todo: pruebas, experimentos y graficas.
all: test conteo experimentos graficas

test:
	cd src && $(PY) test_lcs.py

conteo:
	cd src && $(PY) conteo.py ../resultados/conteo.csv

experimentos:
	cd src && $(PY) experimentos.py ../resultados/resultados.csv

graficas:
	cd src && $(PY) graficas.py ../resultados/resultados.csv ../resultados

# Ejemplo rapido con dos cadenas propias: make ejemplo A=ABCBDAB B=BDCABA
A ?= ABCBDAB
B ?= BDCABA
ejemplo:
	cd src && $(PY) main.py '$(A)' '$(B)'

.PHONY: all test conteo experimentos graficas ejemplo
