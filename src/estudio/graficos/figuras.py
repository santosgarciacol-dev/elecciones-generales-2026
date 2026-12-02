"""Gráficos del informe, generados desde datos/procesados/.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.graficos.figuras
Escribe PNG en informe/figuras/.

Criterios (guía de visualización y docs/guia_estilo.md):
- un solo tono para las barras de partidos: los colores con significado
  (por ejemplo, azul para ganar y rojo para perder) se confundirían con
  los colores de los partidos, lo que choca con la regla de neutralidad;
- un par divergente azul-rojo con gris en el centro solo para el mapa de
  diferencias lphom-CIS, donde no se colorean partidos;
- marcas finas, ejes y rejilla discretos, etiquetas directas selectivas,
  coma decimal.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # sin ventana: solo escribe ficheros
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

RAIZ = Path(__file__).resolve().parents[3]
PROCESADOS = RAIZ / "datos" / "procesados"
SALIDA = RAIZ / "informe" / "figuras"

AZUL = "#257de0"
GRIS_TEXTO = "#666666"
TEXTO = "#191919"
# Divergente: azul (negativo) - gris - rojo (positivo).
DIVERGENTE = LinearSegmentedColormap.from_list("div", ["#257de0", "#efefef", "#ec4647"])

plt.rcParams.update({
    "font.size": 9,
    "axes.edgecolor": "#bbbbbb",
    "axes.labelcolor": TEXTO,
    "xtick.color": GRIS_TEXTO,
    "ytick.color": GRIS_TEXTO,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.formatter.use_locale": False,
})


def coma(x, decimales=1):
    """Número con coma decimal para las etiquetas."""
    return f"{x:.{decimales}f}".replace(".", ",")


def _guardar(fig, nombre):
    SALIDA.mkdir(parents=True, exist_ok=True)
    fig.savefig(SALIDA / nombre, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("escrito", SALIDA / nombre)


def gallagher_por_provincia():
    """Índice de Gallagher de cada provincia frente a sus escaños, 2023."""
    from estudio.leer.interior import leer_totales_provincia
    prov = pd.read_csv(PROCESADOS / "indices_2019_2023" / "provincias.csv",
                       dtype={"eleccion": str, "provincia": str})
    p23 = prov[prov["eleccion"] == "202307"]
    zip23 = RAIZ / "datos" / "originales" / "interior" / "congreso_202307" / "02202307_MESA.zip"
    escanos = leer_totales_provincia(zip23)[["provincia", "escanos"]]
    d = p23.merge(escanos, on="provincia")

    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    ax.scatter(d["escanos"], d["gallagher"], s=22, color=AZUL, edgecolor="white", linewidth=0.8, zorder=3)
    ax.set_xscale("log")
    ax.set_xticks([1, 2, 3, 5, 10, 20, 37])
    ax.set_xticklabels(["1", "2", "3", "5", "10", "20", "37"])
    ax.set_xlabel("Escaños de la provincia (escala logarítmica)")
    ax.set_ylabel("Índice de Gallagher")
    ax.grid(axis="y", color="#eeeeee", linewidth=0.8)
    # Etiquetas directas solo en los extremos: los dos índices más altos y
    # la provincia con más escaños.
    for _, f in d.nlargest(2, "gallagher").iterrows():
        ax.annotate(f["nombre"], (f["escanos"], f["gallagher"]), xytext=(5, 0),
                    textcoords="offset points", fontsize=8, color=GRIS_TEXTO, va="center")
    f = d.loc[d["escanos"].idxmax()]
    ax.annotate(f["nombre"], (f["escanos"], f["gallagher"]), xytext=(0, -12),
                textcoords="offset points", fontsize=8, color=GRIS_TEXTO, ha="center")
    _guardar(fig, "gallagher_provincias_2023.png")


def cambio_por_partido():
    """Cambio de porcentaje de cada grupo de la versión B, 2019-2023."""
    from estudio.indices.por_territorio import agregar_nacional
    from estudio.indices.volatilidad import leer_equivalencias, votos_por_grupo
    from estudio.leer.interior import leer_candidaturas, leer_votos_provincia
    eq = leer_equivalencias(RAIZ / "datos" / "equivalencias" / "candidaturas_2019_2023.csv")
    pct = {}
    for e, carpeta in [("201911", "congreso_201911/02201911"), ("202307", "congreso_202307/02202307")]:
        z = RAIZ / "datos" / "originales" / "interior" / f"{carpeta}_MESA.zip"
        g = votos_por_grupo(agregar_nacional(leer_votos_provincia(z), leer_candidaturas(z)), eq, e, "b")
        total = sum(g.values())
        pct[e] = {k: v / total * 100 for k, v in g.items()}
    grupos = set(pct["201911"]) | set(pct["202307"])
    cambio = pd.Series({k: pct["202307"].get(k, 0) - pct["201911"].get(k, 0) for k in grupos})
    # Solo grupos con un cambio de al menos 0,5 puntos (el resto, en la tabla).
    cambio = cambio[cambio.abs() >= 0.5].sort_values()
    nombres = {"SUMAR": "SUMAR (y antecesores)", "CS": "Cs", "EH BILDU": "EH Bildu", "VOX": "Vox"}

    fig, ax = plt.subplots(figsize=(6.2, 0.32 * len(cambio) + 0.8))
    y = np.arange(len(cambio))
    ax.set_axisbelow(True)  # la rejilla, por debajo de las barras
    ax.barh(y, cambio.values, color=AZUL, height=0.6)
    ax.axvline(0, color="#999999", linewidth=0.8)
    ax.set_yticks(y)
    ax.set_yticklabels([nombres.get(k, k) for k in cambio.index])
    ax.set_xlabel("Cambio en puntos porcentuales (votos a candidaturas)")
    ax.grid(axis="x", color="#eeeeee", linewidth=0.8)
    for yi, v in zip(y, cambio.values):
        ax.text(v + (0.25 if v >= 0 else -0.25), yi, ("+" if v > 0 else "") + coma(v),
                va="center", ha="left" if v >= 0 else "right", fontsize=8, color=TEXTO)
    margen = cambio.abs().max() * 1.25
    ax.set_xlim(-margen, margen)
    _guardar(fig, "cambio_partidos_2019_2023.png")


def h10_intervalos():
    """Diferencia de H10 con su intervalo bootstrap en cada especificación."""
    r = pd.read_csv(PROCESADOS / "h10" / "resultados.csv")
    etiquetas = {
        "principal": "Principal (7 o más; 18-29 frente a 45+)",
        "corte 6": "Nota de 6 o más",
        "corte 8": "Nota de 8 o más",
        "con regionales": "Con partidos territoriales",
        "18-29 frente a 30 o más": "18-29 frente a 30+",
    }
    r = r.iloc[::-1]  # la principal arriba
    fig, ax = plt.subplots(figsize=(6.2, 2.6))
    y = np.arange(len(r))
    ax.hlines(y, r["ic_bootstrap_inf"] * 100, r["ic_bootstrap_sup"] * 100, color=AZUL, linewidth=2)
    ax.scatter(r["diferencia"] * 100, y, s=40, color=AZUL, zorder=3, edgecolor="white", linewidth=0.8)
    ax.axvline(0, color="#999999", linewidth=0.8)
    ax.axvline(5, color=TEXTO, linewidth=0.8, linestyle="--")
    ax.text(5.08, len(r) - 0.55, "umbral pre-registrado:\n5 puntos", fontsize=7,
            color=GRIS_TEXTO, va="top")
    ax.set_yticks(y)
    ax.set_yticklabels([etiquetas[e] for e in r["especificacion"]])
    ax.set_xlabel("Diferencia en puntos (18-29 menos mayores), con intervalo al 95 %")
    ax.grid(axis="x", color="#eeeeee", linewidth=0.8)
    _guardar(fig, "h10_intervalos.png")


def mapa_diferencias_trasvases():
    """Diferencias lphom - CIS en la matriz de transferencias 2019-2023."""
    dif = pd.read_csv(PROCESADOS / "trasvases_2019_2023" / "diferencias_umbral20.csv", index_col=0)
    etiquetas = {
        "PP": "PP", "PSOE": "PSOE", "VOX": "Vox", "IZQUIERDA": "Izq. del PSOE", "CS": "Cs",
        "TERRITORIAL": "Territorial", "OTROS": "Otros", "BLANCO_NULO": "Blanco/nulo",
        "ABSTENCION": "Abstención", "NET_ENTRIES": "Nuevos electores",
    }
    filas = [f for f in etiquetas if f in dif.index]
    columnas = [c for c in etiquetas if c in dif.columns]
    m = dif.loc[filas, columnas]
    limite = np.ceil(np.abs(m.values).max() / 10) * 10
    fig, ax = plt.subplots(figsize=(6.4, 4.6))
    im = ax.imshow(m.values, cmap=DIVERGENTE, vmin=-limite, vmax=limite, aspect="auto")
    ax.set_xticks(range(len(columnas)))
    ax.set_xticklabels([etiquetas[c] for c in columnas], rotation=40, ha="right")
    ax.set_yticks(range(len(filas)))
    ax.set_yticklabels([etiquetas[f] for f in filas])
    ax.set_xlabel("Opción en julio de 2023")
    ax.set_ylabel("Opción en noviembre de 2019")
    for i in range(len(filas)):
        for j in range(len(columnas)):
            v = m.values[i, j]
            if abs(v) >= 5:  # etiqueta solo en las celdas con 5 puntos o más
                ax.text(j, i, coma(v, 0), ha="center", va="center", fontsize=7, color=TEXTO)
    barra = fig.colorbar(im, ax=ax, shrink=0.8)
    barra.set_label("lphom menos CIS (puntos)")
    for s in ax.spines.values():
        s.set_visible(False)
    _guardar(fig, "diferencias_trasvases_2019_2023.png")


def main():
    gallagher_por_provincia()
    cambio_por_partido()
    h10_intervalos()
    mapa_diferencias_trasvases()


if __name__ == "__main__":
    main()
