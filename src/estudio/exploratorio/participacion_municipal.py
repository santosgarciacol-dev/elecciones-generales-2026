"""EXPLORATORIO (no pre-registrado): dónde subió la participación, 2023-2026.

Cambio de la participación sobre el censo de residentes, municipio a
municipio, entre julio de 2023 (definitivos de Interior, sin CERA) y
noviembre de 2026 (provisionales de la web de Interior), y su relación
con el tamaño del municipio y con indicadores del Atlas de renta del INE
(datos de 2023).

Es un análisis descriptivo de MUNICIPIOS. No permite decir nada sobre
personas (falacia ecológica): «sube más en los municipios con más renta»
no significa «votan más las personas con más renta».

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.exploratorio.participacion_municipal
Escribe datos/procesados/exploratorio/participacion_municipal.csv y
participacion_municipal_resumen.csv.
Origen de los datos: Ministerio del Interior; INE (ADRH).
"""

from pathlib import Path

import numpy as np
import pandas as pd

from estudio.leer.interior import leer_mesas
from estudio.leer.provisionales import leer_json

RAIZ = Path(__file__).resolve().parents[3]
ZIP_2023 = RAIZ / "datos" / "originales" / "interior" / "congreso_202307" / "02202307_MESA.zip"
JSON_2026 = RAIZ / "datos" / "originales" / "interior" / "congreso_202611_provisional" / "json"
ADRH_RENTA = RAIZ / "datos" / "originales" / "ine" / "adrh_2024" / "ADRH_30824.csv"
ADRH_DEMO = RAIZ / "datos" / "originales" / "ine" / "adrh_2024" / "ADRH_30832.csv"
SALIDA = RAIZ / "datos" / "procesados" / "exploratorio"

# Tramos de tamaño (censo de 2026) para el resumen.
TRAMOS = [0, 1000, 5000, 20000, 100000, 500000, np.inf]
ETIQUETAS = ["<1.000", "1.000-5.000", "5.000-20.000", "20.000-100.000",
             "100.000-500.000", ">500.000"]


def municipios_2023():
    """Censo y votantes de cada municipio en 2023 (mesas sin CERA)."""
    # Mesas de 2023; el CERA (municipio 999) se quita.
    m = leer_mesas(ZIP_2023)
    m = m[~m["es_cera"]].copy()
    # Votantes de cada mesa = blanco + nulos + candidaturas.
    m["votantes"] = m[["votos_blanco", "votos_nulos", "votos_candidaturas"]].astype(int).sum(axis=1)
    m["censo"] = m["censo_escrutinio"].astype(int)
    # Código INE del municipio: provincia (2) + municipio (3).
    m["municipio_ine"] = m["provincia"] + m["municipio"]
    return m.groupby("municipio_ine", as_index=False)[["censo", "votantes"]].sum()


def municipios_2026():
    """Censo de la noche y votantes de cada municipio en 2026 (provisionales)."""
    filas = []
    # Un fichero por provincia con todos sus municipios en «mapa».
    for ruta in sorted(JSON_2026.glob("provincia_[0-9][0-9]_municipios.json")):
        for m in leer_json(ruta)["mapa"]:
            e = m["escrutinio"]
            filas.append({"municipio_ine": m["codigo"],
                          "censo": e["censoNocheEscrutado"]["pro"],
                          "votantes": e["votosTotales"]["pro"]})
    return pd.DataFrame(filas)


def adrh(ruta, indicadores, periodo="2023"):
    """Indicadores municipales del Atlas de renta (filas sin distrito ni
    sección), en columnas. Las cifras usan punto de millar y coma decimal."""
    # Se lee todo como texto para controlar la conversión de números.
    d = pd.read_csv(ruta, sep=";", dtype=str, encoding="utf-8-sig")
    d.columns = ["municipio", "distrito", "seccion", "indicador", "periodo", "valor"]
    # Solo filas de municipio (sin distrito ni sección), del año pedido.
    d = d[d["distrito"].isna() & d["seccion"].isna() & (d["periodo"] == periodo)]
    d = d[d["indicador"].isin(indicadores)]
    # "17.698" -> 17698; "40,8" -> 40.8. Las celdas vacías quedan NaN.
    d["valor"] = pd.to_numeric(d["valor"].str.replace(".", "", regex=False)
                               .str.replace(",", ".", regex=False), errors="coerce")
    # El código INE son los 5 primeros caracteres ("01001 Alegría-Dulantzi").
    d["municipio_ine"] = d["municipio"].str[:5]
    return d.pivot_table(index="municipio_ine", columns="indicador", values="valor").reset_index()


def tabla():
    """Una fila por municipio con la participación de 2023 y de 2026, el
    cambio en puntos y los indicadores del INE."""
    a = municipios_2023().rename(columns={"censo": "censo_2023", "votantes": "votantes_2023"})
    b = municipios_2026().rename(columns={"censo": "censo_2026", "votantes": "votantes_2026"})
    t = a.merge(b, on="municipio_ine", how="inner")
    # Municipios sin datos provisionales (mesa no transmitida: censo
    # escrutado 0, por ejemplo 25909 en Lleida). Se quitan.
    t = t[t["censo_2026"] > 0].copy()
    t["participacion_2023"] = 100 * t["votantes_2023"] / t["censo_2023"]
    t["participacion_2026"] = 100 * t["votantes_2026"] / t["censo_2026"]
    t["cambio_puntos"] = t["participacion_2026"] - t["participacion_2023"]
    renta = adrh(ADRH_RENTA, ["Renta neta media por hogar"])
    demo = adrh(ADRH_DEMO, ["Porcentaje de población de 65 y más años",
                            "Porcentaje de población menor de 18 años",
                            "Porcentaje de población española"])
    t = t.merge(renta, on="municipio_ine", how="left").merge(demo, on="municipio_ine", how="left")
    t["tramo"] = pd.cut(t["censo_2026"], TRAMOS, labels=ETIQUETAS, right=False)
    return t


def media_ponderada(d, columna, peso="censo_2026"):
    # Media de una columna ponderada por el censo (cada elector cuenta igual).
    return np.average(d[columna], weights=d[peso])


def resumen(t):
    """Cambio medio (ponderado por censo) por tramo de tamaño y por
    quintil de renta neta media por hogar."""
    filas = []
    for tramo, d in t.groupby("tramo", observed=True):
        filas.append({"agrupacion": "tamaño", "grupo": str(tramo), "municipios": len(d),
                      "censo_2026": int(d["censo_2026"].sum()),
                      "participacion_2023": media_ponderada(d, "participacion_2023"),
                      "participacion_2026": media_ponderada(d, "participacion_2026"),
                      "cambio_puntos": media_ponderada(d, "cambio_puntos")})
    con_renta = t.dropna(subset=["Renta neta media por hogar"]).copy()
    # Quintiles de renta entre municipios (1 = la quinta parte con menos renta).
    con_renta["quintil"] = pd.qcut(con_renta["Renta neta media por hogar"], 5, labels=[1, 2, 3, 4, 5])
    for q, d in con_renta.groupby("quintil", observed=True):
        filas.append({"agrupacion": "quintil de renta por hogar (2023)", "grupo": str(q),
                      "municipios": len(d), "censo_2026": int(d["censo_2026"].sum()),
                      "participacion_2023": media_ponderada(d, "participacion_2023"),
                      "participacion_2026": media_ponderada(d, "participacion_2026"),
                      "cambio_puntos": media_ponderada(d, "cambio_puntos")})
    return pd.DataFrame(filas)


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    t = tabla()
    r = resumen(t)
    t.to_csv(SALIDA / "participacion_municipal.csv", index=False)
    r.to_csv(SALIDA / "participacion_municipal_resumen.csv", index=False)
    print("municipios emparejados:", len(t))
    print(r.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
