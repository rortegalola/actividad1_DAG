"""Juego de pruebas: casos conocidos y comparacion aleatoria de las tres versiones."""
import random
import unittest

from recursiva import lcs_recursiva
from hirschberg import lcs_hirschberg
from tabular import lcs_tabular


def es_subsecuencia(s, t):
    it = iter(t)
    return all(c in it for c in s)


CASOS = [
    ("", "", 0),
    ("A", "", 0),
    ("", "ABC", 0),
    ("A", "A", 1),
    ("A", "B", 0),
    ("ABC", "ABC", 3),
    ("ABC", "DEF", 0),
    ("ABCBDAB", "BDCABA", 4),        # ejemplo clasico (Cormen)
    ("AGGTAB", "GXTXAYB", 4),        # GTAB
    ("XMJYAUZ", "MZJAWXU", 4),       # MJAU
]


class TestLCS(unittest.TestCase):
    def comprobar(self, a, b, esperado, funciones):
        for f in funciones:
            r = f(a, b)
            self.assertEqual(len(r), esperado, f"{f.__name__}({a!r}, {b!r}) = {r!r}")
            self.assertTrue(es_subsecuencia(r, a) and es_subsecuencia(r, b), f.__name__)

    def test_casos_conocidos(self):
        for a, b, esp in CASOS:
            self.comprobar(a, b, esp, [lcs_recursiva, lcs_hirschberg, lcs_tabular])

    def test_aleatorio_pequeno(self):
        rnd = random.Random(1)
        for _ in range(300):
            a = "".join(rnd.choice("ACGT") for _ in range(rnd.randint(0, 9)))
            b = "".join(rnd.choice("ACGT") for _ in range(rnd.randint(0, 9)))
            esp = len(lcs_recursiva(a, b))
            self.comprobar(a, b, esp, [lcs_hirschberg, lcs_tabular])

    def test_aleatorio_grande(self):
        rnd = random.Random(2)
        for _ in range(20):
            a = "".join(rnd.choice("ACGT") for _ in range(rnd.randint(50, 300)))
            b = "".join(rnd.choice("ACGT") for _ in range(rnd.randint(50, 300)))
            esp = len(lcs_tabular(a, b))
            self.comprobar(a, b, esp, [lcs_hirschberg])


if __name__ == "__main__":
    unittest.main(verbosity=1)
