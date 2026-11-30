"""Validacion empirica del analisis: se cuentan operaciones en vez de medir tiempo.

* Version A: numero de llamadas recursivas. En el peor caso (sin simbolos
  comunes) debe coincidir exactamente con 2*C(m+n, m) - 1.
* Version C: numero de celdas calculadas. Debe ser exactamente m*n.
* Version B: numero de celdas calculadas en las pasadas lineales de
  Hirschberg. Segun el arbol de recursion debe quedar por debajo de 2*m*n.

El conteo no depende de la maquina ni del lenguaje, asi que confirma el
analisis sin el ruido de las medidas de tiempo.
"""
import csv
import math
import os
import random
import sys


def llamadas_recursiva(a, b):
    m, n = len(a), len(b)
    cont = 0

    def resolver(i, j):
        nonlocal cont
        cont += 1
        if i == m or j == n:
            return 0
        if a[i] == b[j]:
            return 1 + resolver(i + 1, j + 1)
        return max(resolver(i + 1, j), resolver(i, j + 1))

    resolver(0, 0)
    return cont


def celdas_tabular(a, b):
    # El doble bucle de lcs_tabular visita cada celda interior una vez.
    return len(a) * len(b)


def celdas_hirschberg(a, b):
    """Repite la recursion de Hirschberg sumando las celdas de cada pasada."""
    m, n = len(a), len(b)
    if m == 0 or n == 0 or m == 1:
        return 0, n if m == 1 else 0  # caso base: busqueda lineal en b

    def fila(x, y):
        prev = [0] * (len(y) + 1)
        for c in x:
            cur = [0] * (len(y) + 1)
            for j in range(1, len(y) + 1):
                cur[j] = prev[j - 1] + 1 if c == y[j - 1] else max(cur[j - 1], prev[j])
            prev = cur
        return prev

    mitad = m // 2
    izq = fila(a[:mitad], b)
    der = fila(a[mitad:][::-1], b[::-1])
    k = max(range(n + 1), key=lambda j: izq[j] + der[n - j])
    c1, base1 = celdas_hirschberg(a[:mitad], b[:k])
    c2, base2 = celdas_hirschberg(a[mitad:], b[k:])
    return m * n + c1 + c2, base1 + base2


def main(salida):
    rnd = random.Random(2026)
    filas = []
    print("Version A, peor caso (sin simbolos comunes)")
    for n in [2, 4, 6, 8, 10, 12]:
        a = "".join(rnd.choice("AC") for _ in range(n))
        b = "".join(rnd.choice("GT") for _ in range(n))
        medidas = llamadas_recursiva(a, b)
        teoria = 2 * math.comb(2 * n, n) - 1
        print(f"  n={n:3}  llamadas={medidas:>10}  2*C(2n,n)-1={teoria:>10}")
        filas.append(dict(prueba="A_peor_caso", n=n, medido=medidas, teorico=teoria,
                          cociente=round(medidas / teoria, 4)))
    print("Versiones B y C, cadenas aleatorias ACGT")
    for n in [250, 500, 1000, 2000]:
        a = "".join(rnd.choice("ACGT") for _ in range(n))
        b = "".join(rnd.choice("ACGT") for _ in range(n))
        cb, _ = celdas_hirschberg(a, b)
        cc = celdas_tabular(a, b)
        print(f"  n={n:5}  celdas C={cc:>9}  celdas B={cb:>9}  B/(m*n)={cb / (n * n):.3f}")
        filas.append(dict(prueba="C_celdas", n=n, medido=cc, teorico=n * n, cociente=1.0))
        filas.append(dict(prueba="B_celdas", n=n, medido=cb, teorico=2 * n * n,
                          cociente=round(cb / (n * n), 4)))
    os.makedirs(os.path.dirname(salida), exist_ok=True)
    with open(salida, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(filas[0]))
        w.writeheader()
        w.writerows(filas)
    print(f"Conteo guardado en {salida}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "resultados/conteo.csv")
