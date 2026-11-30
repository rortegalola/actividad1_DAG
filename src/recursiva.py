"""Version A. LCS recursiva directa, sin memoizacion.

Aplica la definicion recursiva de la LCS tal cual, sin guardar resultados.
Por eso repite muchisimas llamadas y su coste es exponencial.
"""
import sys

# Python corta la recursion a unas 1000 llamadas anidadas. Lo subimos para
# que no falle con cadenas algo mas largas.
sys.setrecursionlimit(100000)


def lcs_recursiva(a, b):
    """Devuelve una subsecuencia comun mas larga de a y b.

    LCS(i, j) = ""                       si i == len(a) o j == len(b)
              = a[i] + LCS(i+1, j+1)     si a[i] == b[j]
              = la mas larga de LCS(i+1, j) y LCS(i, j+1), en otro caso

    Coste en el peor caso: O(2^(m+n)) en tiempo.
    Memoria: O(m+n) de profundidad de pila.
    """
    m, n = len(a), len(b)

    def resolver(i, j):
        # Caso base: se ha acabado alguna de las dos cadenas.
        if i == m or j == n:
            return ""
        # Si los simbolos coinciden, forman parte de la LCS
        # y avanzamos en las dos cadenas.
        if a[i] == b[j]:
            return a[i] + resolver(i + 1, j + 1)
        # Si no coinciden, probamos a saltar uno de los dos y nos quedamos
        # con la opcion que da la subsecuencia mas larga.
        x = resolver(i + 1, j)
        y = resolver(i, j + 1)
        if len(x) >= len(y):
            return x
        return y

    return resolver(0, 0)
