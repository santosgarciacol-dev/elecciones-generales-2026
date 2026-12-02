"""Validación de la inferencia ecológica con noviembre de 2019 → julio de
2023 (pre-registro, sección 4, paso 2). Se publica salga como salga.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.trasvases.validacion_2019_2023

Escribe en datos/procesados/trasvases_2019_2023/ las matrices de lphom
(umbral principal del 20 % y sensibilidad del 10 %), la matriz del CIS,
las diferencias y un resumen.
"""

from pathlib import Path

import pandas as pd

from estudio.indices.volatilidad import leer_equivalencias
from estudio.leer.cis import leer_3420
from estudio.leer.interior import (
    leer_candidaturas, leer_mesas, leer_votos, leer_votos_provincia,
)
from estudio.trasvases.agregar import votos_por_unidad
from estudio.trasvases.armonizar import censo_por_seccion, unidades
from estudio.trasvases.categorias import categorias_candidaturas
from estudio.trasvases.comparar import comparar, matriz_cis
from estudio.trasvases.ejecutar import ejecutar_por_provincia

RAIZ = Path(__file__).resolve().parents[3]
INTERIOR = RAIZ / "datos" / "originales" / "interior"
ZIPS = {
    "201911": INTERIOR / "congreso_201911" / "02201911_MESA.zip",
    "202307": INTERIOR / "congreso_202307" / "02202307_MESA.zip",
}
ZIP_CIS = RAIZ / "datos" / "originales" / "cis" / "3420" / "MD3420.zip"
EQUIVALENCIAS = RAIZ / "datos" / "equivalencias" / "candidaturas_2019_2023.csv"
SALIDA = RAIZ / "datos" / "procesados" / "trasvases_2019_2023"
INTERMEDIOS = RAIZ / "datos" / "intermedios" / "trasvases_2019_2023"


def main():
    eq = leer_equivalencias(EQUIVALENCIAS)

    # 1. Mesas, votos y categorías de cada elección.
    datos = {}
    for eleccion, ruta in ZIPS.items():
        datos[eleccion] = {
            "mesas": leer_mesas(ruta),
            "votos": leer_votos(ruta),
            "categorias": categorias_candidaturas(
                leer_candidaturas(ruta), leer_votos_provincia(ruta), eq, eleccion
            ),
        }

    censo_2019 = censo_por_seccion(datos["201911"]["mesas"])
    censo_2023 = censo_por_seccion(datos["202307"]["mesas"])

    SALIDA.mkdir(parents=True, exist_ok=True)
    prop_cis, n_cis = matriz_cis(leer_3420(ZIP_CIS))
    prop_cis.to_csv(SALIDA / "cis_proporciones.csv")
    n_cis.rename("entrevistas").to_csv(SALIDA / "cis_entrevistas.csv")

    resumen = []
    # 2. Inferencia con el umbral principal (20 %) y la sensibilidad (10 %).
    for umbral in [0.20, 0.10]:
        etiqueta = f"umbral{int(umbral * 100)}"
        u = unidades(censo_2019, censo_2023, umbral)
        origen = votos_por_unidad(
            datos["201911"]["mesas"], datos["201911"]["votos"],
            datos["201911"]["categorias"], u, "antes",
        )
        destino = votos_por_unidad(
            datos["202307"]["mesas"], datos["202307"]["votos"],
            datos["202307"]["categorias"], u, "despues",
        )
        r = ejecutar_por_provincia(origen, destino, INTERMEDIOS, etiqueta)
        r["proporciones"].to_csv(SALIDA / f"lphom_{etiqueta}_proporciones.csv")
        r["votos"].to_csv(SALIDA / f"lphom_{etiqueta}_votos.csv")
        r["provincias"].to_csv(SALIDA / f"lphom_{etiqueta}_provincias.csv", index=False)

        # 3. Comparación con el CIS.
        diferencias, media = comparar(r["proporciones"], r["votos"], prop_cis)
        diferencias.to_csv(SALIDA / f"diferencias_{etiqueta}.csv")
        resumen.append({
            "umbral": umbral,
            "unidades": len(origen),
            "HETe_mediana_provincias": r["provincias"]["HETe"].median(),
            "provincias_agrupadas": ",".join(
                r["provincias"].loc[r["provincias"]["agrupada_por_distrito"], "provincia"]
            ),
            "diferencia_media_puntos": media,
        })

    pd.DataFrame(resumen).to_csv(SALIDA / "resumen.csv", index=False)
    print(pd.DataFrame(resumen))


if __name__ == "__main__":
    main()
