"""Version C. LCS con programacion dinamica tabular.

Se rellena una tabla con las longitudes de la LCS de todos los prefijos y
despues se recorre hacia atras para sacar la subsecuencia.
"""


def lcs_tabular(a, b):
    """Devuelve una subsecuencia comun mas larga de a y b.

    L[i][j] = longitud de la LCS de a[:i] y b[:j].
    Coste O(m*n) en tiempo y O(m*n) en memoria.
    """
    m, n = len(a), len(b)

    # Tabla de (m+1) x (n+1) llena de ceros. La fila 0 y la columna 0 son
    # el caso de una cadena vacia, cuya LCS mide 0.
    L = [[0] * (n + 1) for _ in range(m + 1)]

    # 1) Rellenar la tabla fila a fila.
    for i in range(1, m + 1):
        ai = a[i - 1]
        fila = L[i]          # fila que estamos rellenando
        previa = L[i - 1]    # fila de arriba, ya calculada
        for j in range(1, n + 1):
            if ai == b[j - 1]:
                # Coinciden: la diagonal mas uno.
                fila[j] = previa[j - 1] + 1
            else:
                # No coinciden: el mayor entre izquierda y arriba.
                if fila[j - 1] >= previa[j]:
                    fila[j] = fila[j - 1]
                else:
                    fila[j] = previa[j]

    # 2) Reconstruir la subsecuencia empezando en L[m][n] y yendo hacia atras.
    res = []
    i, j = m, n
    while i > 0 and j > 0:
        if a[i - 1] == b[j - 1]:
            # Este simbolo esta en la LCS: lo guardamos y vamos en diagonal.
            res.append(a[i - 1])
            i -= 1
            j -= 1
        elif L[i - 1][j] >= L[i][j - 1]:
            i -= 1   # subimos
        else:
            j -= 1   # vamos a la izquierda

    # Hemos ido recogiendo los simbolos del final al principio.
    res.reverse()
    return "".join(res)
