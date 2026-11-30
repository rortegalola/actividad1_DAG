"""Version B. LCS con divide y conquista (algoritmo de Hirschberg, 1975).

Hace el mismo trabajo que la version tabular, O(m*n), pero sin guardar la
tabla entera: solo necesita memoria O(m + n).
"""


def ultima_fila(a, b):
    """Ultima fila de la tabla de programacion dinamica de a contra b.

    Devuelve una lista K donde K[j] = longitud de la LCS de a y b[:j].
    Solo guarda dos filas a la vez (la anterior y la actual), por eso la
    memoria es O(len(b)) y no O(len(a) * len(b)).
    """
    n = len(b)
    previa = [0] * (n + 1)
    for ai in a:
        actual = [0] * (n + 1)
        for j in range(1, n + 1):
            if ai == b[j - 1]:
                actual[j] = previa[j - 1] + 1
            else:
                if actual[j - 1] >= previa[j]:
                    actual[j] = actual[j - 1]
                else:
                    actual[j] = previa[j]
        previa = actual
    return previa


def lcs_hirschberg(a, b):
    """Devuelve una subsecuencia comun mas larga de a y b.

    Idea:
      1. Partir a por la mitad.
      2. Calcular la ultima fila de la primera mitad contra b (hacia delante)
         y la de la segunda mitad contra b (las dos cadenas al reves).
      3. Buscar el punto k donde conviene cortar b para que las dos partes
         sumen la LCS mas larga.
      4. Resolver cada mitad por separado y juntar los resultados.

    Recurrencia: T(m, n) = c*m*n + T(m/2, k) + T(m/2, n-k)  ->  O(m*n).
    Memoria: O(m + n) de trabajo mas O(log m) de pila.
    """
    m, n = len(a), len(b)

    # Casos base.
    if m == 0 or n == 0:
        return ""
    if m == 1:
        # a tiene un solo simbolo: la LCS es ese simbolo si aparece en b.
        if a in b:
            return a
        return ""

    # Paso 1: dividir a por la mitad.
    mitad = m // 2

    # Paso 2: las dos pasadas que solo guardan una fila.
    izq = ultima_fila(a[:mitad], b)
    der = ultima_fila(a[mitad:][::-1], b[::-1])

    # Paso 3: mejor corte k de b, el que maximiza izq[k] + der[n-k].
    mejor, k = -1, 0
    for j in range(n + 1):
        v = izq[j] + der[n - j]
        if v > mejor:
            mejor, k = v, j

    # Paso 4: resolver las dos mitades y concatenar.
    return lcs_hirschberg(a[:mitad], b[:k]) + lcs_hirschberg(a[mitad:], b[k:])
