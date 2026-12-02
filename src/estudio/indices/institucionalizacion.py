"""Institucionalización del sistema de partidos e innovación, 1986-2026.

EXPLORATORIO (no pre-registrado). Medidas de Chiaramonte y Emanuele:

- PSI (Chiaramonte y Emanuele, 2019, Italian Political Science Review,
  49(1), 1-23, pp. 5-7): 100 menos la media ponderada de
  (volatilidad total + regeneración) / 2 en las tres últimas elecciones.
  Peso k = 3 - d, con d = meses desde esa elección hasta la última / 53
  (legislatura media de Europa occidental). Por debajo de 85, sistema
  «comparativamente poco institucionalizado» (nota 12).
- Innovación (PSInn; Emanuele y Chiaramonte, 2018, Party Politics,
  24(5), pp. 8-9 del manuscrito): votos de los partidos que superan el
  1 % por primera vez. Aquí, aproximación por pares: porcentaje en la
  elección t de los grupos (versión B) que estaban por debajo del 1 % en
  t-1 y lo superan en t. Como en los autores (apéndice, pp. 39-40), un
  partido que baja del 1 % y vuelve a superarlo cuenta otra vez (en 2026,
  el BNG).

Se usa la versión B de la serie (regla de Bartolini y Mair, como
Emanuele). 2026, con los provisionales.

Ejecutar desde la raíz del proyecto (después de serie_historica):
    uv run python -m estudio.indices.institucionalizacion
Escribe datos/procesados/serie_historica/institucionalizacion.csv.
"""

from pathlib import Path

import pandas as pd

from estudio.indices.serie_historica import CARPETA_EQUIVALENCIAS, PARES, votos_nacionales
from estudio.indices.volatilidad import leer_equivalencias, votos_por_grupo

RAIZ = Path(__file__).resolve().parents[3]
CARPETA = RAIZ / "datos" / "procesados" / "serie_historica"
NACIONAL_2026 = RAIZ / "datos" / "procesados" / "provisional_2026" / "candidaturas_nacional.csv"

# Fecha (AAAAMM) de cada elección que se compara, para los pesos del PSI.
FECHA = {e: despues for _, e, _, despues, _ in PARES}
FECHA["2026"] = "202611"
UMBRAL = 1.0           # % del voto nacional (Emanuele)
LEGISLATURA = 53       # meses (Chiaramonte y Emanuele, 2019, nota 10)
CORTE_PSI = 85         # por debajo: poco institucionalizado


def meses(a, b):
    """Meses entre dos fechas AAAAMM (b posterior a a)."""
    return (int(b[:4]) - int(a[:4])) * 12 + int(b[4:]) - int(a[4:])


def psi(serie_b, eleccion, orden):
    """PSI de una elección con ella y las dos anteriores.

    serie_b: tabla de volatilidad (versión b) con eleccion, total y
    regeneracion. orden: lista de elecciones en orden."""
    # La elección y las dos anteriores.
    i = orden.index(eleccion)
    tres = orden[i - 2:i + 1]
    numerador, pesos = 0.0, 0.0
    for e in tres:
        # Peso: 3 menos los meses hasta la última, en legislaturas medias.
        k = 3 - meses(FECHA[e], FECHA[eleccion]) / LEGISLATURA
        fila = serie_b.loc[e]
        numerador += k * (fila["total"] + fila["regeneracion"]) / 2
        pesos += k
    return 100 - numerador / pesos


def innovacion(grupos_antes, grupos_despues):
    """% en la elección posterior de los grupos que cruzan el 1 % hacia
    arriba (por debajo antes, por encima después)."""
    ta, td = sum(grupos_antes.values()), sum(grupos_despues.values())
    total = 0.0
    for g, v in grupos_despues.items():
        antes = 100 * grupos_antes.get(g, 0) / ta
        despues = 100 * v / td
        if antes < UMBRAL <= despues:
            total += despues
    return total


def innovacion_serie():
    """Innovación de cada elección de la serie, con las tablas de pares."""
    nacionales, filas = {}, []
    for par, eleccion, antes, despues, fichero in PARES:
        for f in (antes, despues):
            if f not in nacionales:
                nacionales[f] = votos_nacionales(f)
        eq = leer_equivalencias(CARPETA_EQUIVALENCIAS / fichero)
        ga = votos_por_grupo(nacionales[antes], eq, antes, "b")
        gd = votos_por_grupo(nacionales[despues], eq, despues, "b")
        filas.append({"eleccion": eleccion, "innovacion": innovacion(ga, gd)})
    # 2023 → 2026 con los provisionales.
    eq = leer_equivalencias(CARPETA_EQUIVALENCIAS / "candidaturas_2023_2026.csv")
    n26 = pd.read_csv(NACIONAL_2026, dtype={"agrupacion": str}).rename(columns={"agrupacion": "cod_cand"})
    ga = votos_por_grupo(nacionales["202307"], eq, "202307", "b")
    gd = votos_por_grupo(n26, eq, "202611", "b")
    filas.append({"eleccion": "2026", "innovacion": innovacion(ga, gd)})
    return pd.DataFrame(filas)


def calcular():
    vol = pd.read_csv(CARPETA / "volatilidad.csv", dtype={"eleccion": str})
    b = vol[vol["version"] == "b"].copy()
    b.loc[b["par"] == "2023-2026", "eleccion"] = "2026"
    b = b.set_index("eleccion")
    orden = list(b.index)
    filas = [{"eleccion": e, "psi": psi(b, e, orden)} for e in orden[2:]]
    t = pd.DataFrame(filas).merge(innovacion_serie(), on="eleccion", how="right")
    t["poco_institucionalizado"] = t["psi"] < CORTE_PSI
    t["datos"] = ["2026 provisional" if e == "2026" else "definitivos" for e in t["eleccion"]]
    return t


def main():
    t = calcular()
    t.to_csv(CARPETA / "institucionalizacion.csv", index=False)
    print(t.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
