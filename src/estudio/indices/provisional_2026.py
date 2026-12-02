"""Índices de 2026 con los resultados PROVISIONALES (entrega E1).

Regla de provisionales y definitivos: docs/decisiones.md (02/12/2026).
Toda cifra que sale de aquí es provisional (escrutinio provisional del
99,99 % de las mesas, sin voto exterior, descargado el 02/12/2026).

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.indices.provisional_2026

Escribe en datos/procesados/provisional_2026/:
- nacional.csv: participación sobre el CER, número efectivo de partidos
  (votos y escaños) e índice de Gallagher;
- provincias.csv: lo mismo por provincia, y si el D'Hondt propio
  reproduce los escaños provisionales;
- volatilidad_2023_2026.csv: Pedersen de julio de 2023 (definitivos) a
  noviembre de 2026 (provisionales), versiones A y B, con componentes.

Origen de los datos: Ministerio del Interior.
"""

from pathlib import Path

import pandas as pd

from estudio.escanos.dhondt import repartir_dhondt
from estudio.indices.basicos import gallagher, numero_efectivo, participacion
from estudio.indices.por_territorio import agregar_nacional
from estudio.indices.volatilidad import (
    descomponer_volatilidad, leer_equivalencias, votos_por_grupo,
)
from estudio.leer.interior import leer_candidaturas, leer_votos_provincia
from estudio.leer.provisionales import (
    candidaturas, leer_json, resumen_ambito, votos_por_agrupacion,
)

RAIZ = Path(__file__).resolve().parents[3]
CARPETA_JSON = RAIZ / "datos" / "originales" / "interior" / "congreso_202611_provisional" / "json"
ZIP_2023 = RAIZ / "datos" / "originales" / "interior" / "congreso_202307" / "02202307_MESA.zip"
EQUIVALENCIAS = RAIZ / "datos" / "equivalencias" / "candidaturas_2023_2026.csv"
SALIDA = RAIZ / "datos" / "procesados" / "provisional_2026"
ETIQUETA = "provisional (escrutinio del 99,99 %, sin CERA; descarga del 02/12/2026)"


def provincias_2026(tabla_candidaturas):
    """Una fila por provincia con totales, índices y comprobación D'Hondt,
    y la tabla larga de votos por provincia y agrupación."""
    filas, largas = [], []
    for ruta in sorted(CARPETA_JSON.glob("provincia_[0-9][0-9].json")):
        datos = leer_json(ruta)
        r = resumen_ambito(datos)
        v = votos_por_agrupacion(datos, tabla_candidaturas)
        escanos_provincia = int(v["escanos"].sum())
        # D'Hondt propio con los votos provisionales de la provincia.
        calculado = repartir_dhondt(
            dict(zip(v["agrupacion"], v["votos"])), escanos_provincia, r["votos_blanco"]
        )
        coincide = all(calculado[a] == e for a, e in zip(v["agrupacion"], v["escanos"]))
        filas.append({
            "provincia": r["codigo"].zfill(2),
            "nombre": r["nombre"],
            "mesas_escrutadas_pct": r["mesas_escrutadas_pct"],
            "censo_noche": r["censo_noche"],
            "votantes": r["votantes"],
            "participacion_cer": participacion(r["votantes"], r["censo_noche"]),
            "escanos": escanos_provincia,
            "nep_votos": numero_efectivo(v["votos"].tolist()),
            "nep_escanos": numero_efectivo(v["escanos"].tolist()),
            "gallagher": gallagher(v["votos"].tolist(), v["escanos"].tolist()),
            "dhondt_reproduce_escanos": coincide,
        })
        v = v.assign(provincia=r["codigo"].zfill(2), votos_blanco=r["votos_blanco"])
        largas.append(v)
    return pd.DataFrame(filas), pd.concat(largas, ignore_index=True)


def main():
    c = candidaturas(CARPETA_JSON / "candidaturas_getPartidosColorAgrup.json")
    datos_nac = leer_json(CARPETA_JSON / "nacional_1.json")
    r = resumen_ambito(datos_nac)
    v = votos_por_agrupacion(datos_nac, c)

    nacional = pd.DataFrame([{
        "eleccion": "202611",
        "datos": ETIQUETA,
        "mesas_escrutadas_pct": r["mesas_escrutadas_pct"],
        "censo_noche": r["censo_noche"],
        "votantes": r["votantes"],
        "participacion_cer": participacion(r["votantes"], r["censo_noche"]),
        "votos_blanco": r["votos_blanco"],
        "votos_nulos": r["votos_nulos"],
        "votos_candidaturas": r["votos_candidaturas"],
        "nep_votos": numero_efectivo(v["votos"].tolist()),
        "nep_escanos": numero_efectivo(v["escanos"].tolist()),
        "gallagher": gallagher(v["votos"].tolist(), v["escanos"].tolist()),
    }])
    provincias, largas = provincias_2026(c)

    # Pedersen: 2023 con los definitivos (cabeceras de Interior) y 2026
    # con los provisionales (agrupaciones de la web).
    eq = leer_equivalencias(EQUIVALENCIAS)
    nac_2023 = agregar_nacional(leer_votos_provincia(ZIP_2023), leer_candidaturas(ZIP_2023))
    nac_2026 = v.rename(columns={"agrupacion": "cod_cand"})
    volatilidad = []
    for version in ["a", "b"]:
        antes = votos_por_grupo(nac_2023, eq, "202307", version)
        despues = votos_por_grupo(nac_2026, eq, "202611", version)
        volatilidad.append({"version": version, "datos_2026": ETIQUETA,
                            **descomponer_volatilidad(antes, despues)})

    SALIDA.mkdir(parents=True, exist_ok=True)
    nacional.to_csv(SALIDA / "nacional.csv", index=False)
    provincias.to_csv(SALIDA / "provincias.csv", index=False)
    v.to_csv(SALIDA / "candidaturas_nacional.csv", index=False)
    largas.to_csv(SALIDA / "candidaturas_provincias.csv", index=False)
    pd.DataFrame(volatilidad).to_csv(SALIDA / "volatilidad_2023_2026.csv", index=False)
    print(nacional.T.to_string())
    print(pd.DataFrame(volatilidad).to_string())
    print("D'Hondt reproduce los escaños en", int(provincias["dhondt_reproduce_escanos"].sum()), "de 52 provincias")


if __name__ == "__main__":
    main()
