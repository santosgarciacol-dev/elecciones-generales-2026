"""Índices de la línea de base: noviembre de 2019 y julio de 2023.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.indices.linea_base

Escribe en datos/procesados/indices_2019_2023/:
- nacional.csv: participación (con y sin CERA), número efectivo de
  partidos (votos y escaños) e índice de Gallagher de cada elección;
- provincias.csv: lo mismo por provincia;
- volatilidad.csv: Pedersen de 2019 a 2023 en las dos versiones y sus
  componentes (regeneración, alteración, otros), y la variante con el
  criterio de Emanuele para compararla con su serie.

Origen de los datos: Ministerio del Interior.
"""

from pathlib import Path

import pandas as pd

from estudio.indices.basicos import participacion
from estudio.indices.por_territorio import (
    agregar_nacional, indices_nacionales, indices_provincias,
    participacion_provincias,
)
from estudio.indices.volatilidad import (
    descomponer_volatilidad, leer_equivalencias, votos_por_grupo,
)
from estudio.leer.interior import (
    leer_candidaturas, leer_mesas, leer_totales_provincia, leer_votos_provincia,
)

RAIZ = Path(__file__).resolve().parents[3]
INTERIOR = RAIZ / "datos" / "originales" / "interior"
ZIPS = {
    "201911": INTERIOR / "congreso_201911" / "02201911_MESA.zip",
    "202307": INTERIOR / "congreso_202307" / "02202307_MESA.zip",
}
EQUIVALENCIAS = RAIZ / "datos" / "equivalencias" / "candidaturas_2019_2023.csv"
SALIDA = RAIZ / "datos" / "procesados" / "indices_2019_2023"

# Criterio de Emanuele para las candidaturas en las que difiere del de
# este estudio (docs/decisiones.md, 02/12/2026; tests/test_volatilidad.py).
CRITERIO_EMANUELE = {
    "201911": {"000051": "MAS PAIS-CHA-EQUO", "000015": "CHA"},
    "202307": {"000055": "PDECAT"},
}


def main():
    nacional, provincias, nacionales_cand = [], [], {}
    for eleccion, ruta in ZIPS.items():
        totales = leer_totales_provincia(ruta)
        votos_prov = leer_votos_provincia(ruta)
        part = participacion_provincias(totales, leer_mesas(ruta))
        nac = agregar_nacional(votos_prov, leer_candidaturas(ruta))
        nacionales_cand[eleccion] = nac
        ind = indices_nacionales(nac)
        nacional.append({
            "eleccion": eleccion,
            "participacion_cer": participacion(
                part["votantes_cer"].sum(), part["censo_cer"].sum()
            ),
            "participacion_con_cera": participacion(
                part["votantes_total"].sum(), part["censo_escrutinio_total"].sum()
            ),
            **ind,
        })
        prov = indices_provincias(votos_prov).merge(
            part[["provincia", "nombre", "participacion_cer"]], on="provincia"
        )
        prov.insert(0, "eleccion", eleccion)
        provincias.append(prov)

    eq = leer_equivalencias(EQUIVALENCIAS)
    volatilidad = []
    for version in ["a", "b"]:
        antes = votos_por_grupo(nacionales_cand["201911"], eq, "201911", version)
        despues = votos_por_grupo(nacionales_cand["202307"], eq, "202307", version)
        volatilidad.append({"version": version, **descomponer_volatilidad(antes, despues)})
    # Variante para comparar con Emanuele (versión B con su criterio en
    # las tres candidaturas en que difiere).
    antes = votos_por_grupo(nacionales_cand["201911"], eq, "201911", "b",
                            cambios=CRITERIO_EMANUELE["201911"])
    despues = votos_por_grupo(nacionales_cand["202307"], eq, "202307", "b",
                              cambios=CRITERIO_EMANUELE["202307"])
    volatilidad.append({"version": "b_criterio_emanuele",
                        **descomponer_volatilidad(antes, despues)})

    SALIDA.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(nacional).to_csv(SALIDA / "nacional.csv", index=False)
    pd.concat(provincias).to_csv(SALIDA / "provincias.csv", index=False)
    pd.DataFrame(volatilidad).to_csv(SALIDA / "volatilidad.csv", index=False)
    print(pd.DataFrame(nacional).to_string())
    print(pd.DataFrame(volatilidad).to_string())


if __name__ == "__main__":
    main()
