"""Experimentos: tiempo de CPU y memoria maxima de las tres versiones.

Para cada pareja de cadenas y cada version:
  * tiempo de CPU con time.process_time(), mediana de REPETICIONES medidas
    sin tracemalloc activo (tracemalloc ralentiza el codigo). En cada medida
    la funcion se repite hasta acumular al menos TIEMPO_MINIMO segundos y se
    divide por el numero de vueltas, porque en Windows process_time() solo
    avanza de 15,6 en 15,6 ms y los casos rapidos saldrian 0;
  * memoria maxima con tracemalloc (pico de memoria reservada por Python
    durante la llamada), en una ejecucion aparte.

La version A se mide solo con cadenas cortas y con un tiempo limite, porque
su coste es exponencial.
"""
import csv
import multiprocessing
import os
import queue
import random
import statistics
import sys
import time
import tracemalloc

from main import VERSIONES

SEMILLA = 2026
ALFABETO = "ACGT"
REPETICIONES = 3
TIEMPO_MINIMO = 0.2  # segundos de CPU que acumula cada medida
LIMITE_A = 60  # segundos por ejecucion de la version A

SERIE_PEQUENA = [8, 12, 16, 20, 24]               # A, B y C, cadenas al azar
SERIE_PEOR_A = [4, 6, 8, 10, 12, 14]              # A, B y C, sin simbolos comunes
SERIE_GRANDE = [250, 500, 1000, 2000, 4000]       # B y C


class TiempoAgotado(Exception):
    pass


def generar_pareja(n, rnd, peor=False):
    """Pareja aleatoria de longitud n. Con peor=True las cadenas no comparten
    ningun simbolo (a sobre {A,C}, b sobre {G,T}), que es el peor caso de A."""
    alf_a, alf_b = ("AC", "GT") if peor else (ALFABETO, ALFABETO)
    a = "".join(rnd.choice(alf_a) for _ in range(n))
    b = "".join(rnd.choice(alf_b) for _ in range(n))
    return a, b


def una_vez_tiempo(f, a, b):
    """Devuelve (tiempo de CPU de una ejecucion de f, resultado).

    Si f tarda muy poco, el reloj no llega a moverse (en Windows avanza a
    saltos de 15,6 ms). Por eso repetimos f hasta acumular TIEMPO_MINIMO
    segundos y dividimos el total entre el numero de vueltas.
    """
    vueltas = 0
    t0 = time.process_time()
    while True:
        r = f(a, b)
        vueltas += 1
        total = time.process_time() - t0
        if total >= TIEMPO_MINIMO:
            break
    return total / vueltas, r


def una_vez_memoria(f, a, b):
    """Ejecuta f una vez con tracemalloc y devuelve el pico de memoria."""
    tracemalloc.start()
    tracemalloc.reset_peak()
    try:
        f(a, b)
        _, pico = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return pico


def _trabajo_hijo(cola, medida, f, a, b):
    # Esto se ejecuta en el proceso hijo: mide y manda el resultado al padre.
    cola.put(medida(f, a, b))


def con_limite(medida, f, a, b, limite):
    """Ejecuta medida(f, a, b) con un tiempo limite en segundos.

    Sin limite se ejecuta tal cual. Con limite se lanza en un proceso aparte
    y, si no ha terminado a tiempo, se mata el proceso y se lanza
    TiempoAgotado. Se hace asi, y no con signal.alarm, porque signal.alarm
    no existe en Windows. El tiempo de CPU se mide dentro del hijo, asi que
    el coste de crear el proceso no entra en la medida.
    """
    if not limite:
        return medida(f, a, b)
    cola = multiprocessing.Queue()
    hijo = multiprocessing.Process(target=_trabajo_hijo, args=(cola, medida, f, a, b))
    hijo.start()
    try:
        return cola.get(timeout=limite)
    except queue.Empty:
        raise TiempoAgotado()
    finally:
        if hijo.is_alive():
            hijo.terminate()
        hijo.join()


def medir_tiempo(f, a, b, limite=None):
    """Mediana del tiempo de CPU en REPETICIONES ejecuciones."""
    tiempos = []
    for _ in range(REPETICIONES):
        t, r = con_limite(una_vez_tiempo, f, a, b, limite)
        tiempos.append(t)
    return statistics.median(tiempos), r


def medir_memoria(f, a, b, limite=None):
    """Pico de memoria de una ejecucion, medido con tracemalloc."""
    return con_limite(una_vez_memoria, f, a, b, limite)


def main(salida):
    rnd = random.Random(SEMILLA)
    filas = []
    plan = [("peor_A", n, list(VERSIONES)) for n in SERIE_PEOR_A]
    plan += [("pequena", n, list(VERSIONES)) for n in SERIE_PEQUENA]
    plan += [("grande", n, ["B_hirschberg", "C_tabular"]) for n in SERIE_GRANDE]

    for serie, n, versiones in plan:
        a, b = generar_pareja(n, rnd, peor=(serie == "peor_A"))
        longitudes = set()
        for v in versiones:
            f = VERSIONES[v]
            limite = LIMITE_A if v == "A_recursiva" else None
            try:
                t, r = medir_tiempo(f, a, b, limite)
                # tracemalloc hace el codigo mas lento: damos mas margen.
                mem = medir_memoria(f, a, b, limite and 3 * limite)
                longitudes.add(len(r))
                fila = dict(serie=serie, n=n, version=v, cpu_s=round(t, 6),
                            mem_kib=round(mem / 1024, 1), lcs_len=len(r), estado="ok")
            except TiempoAgotado:
                fila = dict(serie=serie, n=n, version=v, cpu_s="", mem_kib="",
                            lcs_len="", estado=f">{LIMITE_A}s")
            filas.append(fila)
            print(f"{serie:8} n={n:5} {v:13} cpu={fila['cpu_s']!s:>10} s  "
                  f"mem={fila['mem_kib']!s:>10} KiB  lcs={fila['lcs_len']} {fila['estado']}",
                  flush=True)
        if len(longitudes) > 1:
            sys.exit(f"ERROR: las versiones no coinciden para n={n}: {longitudes}")

    os.makedirs(os.path.dirname(salida), exist_ok=True)
    with open(salida, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    print(f"Resultados guardados en {salida}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "resultados/resultados.csv")
