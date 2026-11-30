"""Programa principal: reune las tres versiones de la LCS y las ejecuta.

Cada version esta en su propio archivo:
  recursiva.py   -> version A, recursiva directa
  hirschberg.py  -> version B, divide y conquista de Hirschberg
  tabular.py     -> version C, programacion dinamica tabular

Uso:
  python3 main.py                  # ejemplo con ABCBDAB y BDCABA
  python3 main.py CADENA1 CADENA2  # con tus propias cadenas
"""
import sys

from recursiva import lcs_recursiva
from hirschberg import lcs_hirschberg
from tabular import lcs_tabular

# Diccionario con las tres versiones. Lo usan tambien experimentos.py y
# las pruebas para recorrerlas todas con un bucle.
VERSIONES = {
    "A_recursiva": lcs_recursiva,
    "B_hirschberg": lcs_hirschberg,
    "C_tabular": lcs_tabular,
}


def main():
    if len(sys.argv) == 3:
        a, b = sys.argv[1], sys.argv[2]
    else:
        a, b = "ABCBDAB", "BDCABA"   # ejemplo clasico del libro de Cormen

    print(f"Cadena 1: {a}")
    print(f"Cadena 2: {b}")
    for nombre, funcion in VERSIONES.items():
        resultado = funcion(a, b)
        print(f"{nombre:13} -> {resultado!r} (longitud {len(resultado)})")


if __name__ == "__main__":
    main()
