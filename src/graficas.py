"""Genera las tablas (Markdown) y graficas (PNG) a partir de resultados.csv.

Necesita matplotlib solo para las graficas; si no esta instalado, genera las
tablas y avisa.
"""
import csv
import os
import sys

NOMBRES = {"A_recursiva": "A recursiva", "B_hirschberg": "B Hirschberg", "C_tabular": "C tabular"}


def leer(ruta):
    with open(ruta) as fh:
        return list(csv.DictReader(fh))


def tabla_md(filas, serie):
    sel = [f for f in filas if f["serie"] == serie]
    ns = sorted({int(f["n"]) for f in sel})
    vers = [v for v in NOMBRES if any(f["version"] == v for f in sel)]
    cab = "| n | " + " | ".join(f"{NOMBRES[v]} CPU (ms) | {NOMBRES[v]} memoria (KiB)" for v in vers) + " |"
    sep = "|---" * (1 + 2 * len(vers)) + "|"
    lineas = [cab, sep]
    for n in ns:
        celdas = [str(n)]
        for v in vers:
            f = next(x for x in sel if int(x["n"]) == n and x["version"] == v)
            if f["estado"] != "ok":
                celdas += [f["estado"], "-"]
            else:
                celdas += [f"{float(f['cpu_s'])*1000:.3g}", f"{float(f['mem_kib']):.1f}"]
        lineas.append("| " + " | ".join(celdas) + " |")
    return "\n".join(lineas)


def graficas(filas, carpeta):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        import matplotlib.ticker
    except ImportError:
        print("matplotlib no esta instalado: se omiten las graficas")
        return
    estilos = {"A_recursiva": "o-", "B_hirschberg": "s-", "C_tabular": "^-"}

    def dibujar(series, campo, etiqueta, fichero, titulo, logy=True, logx=False):
        fig, ax = plt.subplots(figsize=(6, 3.6), dpi=150)
        for v in NOMBRES:
            pts = [(int(f["n"]), float(f[campo])) for f in filas
                   if f["serie"] in series and f["version"] == v and f["estado"] == "ok"]
            if pts:
                pts.sort()
                ax.plot(*zip(*pts), estilos[v], label=NOMBRES[v], markersize=4)
        if logy:
            ax.set_yscale("log")
        if logx:
            ax.set_xscale("log")
            ns = sorted({int(f["n"]) for f in filas if f["serie"] in series})
            ax.set_xticks(ns, [str(n) for n in ns])
            ax.xaxis.set_minor_locator(matplotlib.ticker.NullLocator())
        ax.set_xlabel("longitud n de cada cadena")
        ax.set_ylabel(etiqueta)
        ax.set_title(titulo, fontsize=10)
        ax.grid(True, alpha=0.3, which="both")
        ax.legend(fontsize=8)
        fig.tight_layout()
        fig.savefig(os.path.join(carpeta, fichero))
        plt.close(fig)

    dibujar(["peor_A"], "cpu_s", "tiempo de CPU (s)", "tiempo_peor_A.png",
            "Cadenas sin símbolos comunes (peor caso de A)")
    dibujar(["pequena"], "cpu_s", "tiempo de CPU (s)", "tiempo_pequenas.png",
            "Cadenas cortas aleatorias (alfabeto ACGT)")
    dibujar(["grande"], "cpu_s", "tiempo de CPU (s)", "tiempo_grandes.png",
            "Cadenas largas aleatorias: B frente a C (ejes log-log)", logx=True)
    dibujar(["grande"], "mem_kib", "memoria máxima (KiB)", "memoria_grandes.png",
            "Memoria máxima con cadenas largas: B frente a C (ejes log-log)", logx=True)


def main(ruta_csv, carpeta):
    filas = leer(ruta_csv)
    os.makedirs(carpeta, exist_ok=True)
    with open(os.path.join(carpeta, "tablas.md"), "w") as fh:
        for serie, titulo in [("peor_A", "Peor caso de A"), ("pequena", "Cadenas cortas"),
                              ("grande", "Cadenas largas")]:
            fh.write(f"### {titulo}\n\n{tabla_md(filas, serie)}\n\n")
    graficas(filas, carpeta)
    print(f"Tablas y graficas en {carpeta}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "resultados/resultados.csv",
         sys.argv[2] if len(sys.argv) > 2 else "resultados")
