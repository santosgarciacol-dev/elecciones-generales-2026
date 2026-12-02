"""Índices calculados por provincia y para el total de España.

Aplica las funciones de basicos.py a las tablas que leen los
lectores de Interior (estudio.leer.interior).
"""

import pandas as pd

from estudio.indices.basicos import gallagher, numero_efectivo, participacion

# Columnas de recuento que comparten el fichero 07 (totales
# provinciales) y el fichero 09 (mesas).
COLUMNAS_RECUENTO = [
    "censo_escrutinio", "votos_blanco", "votos_nulos", "votos_candidaturas",
]


def participacion_provincias(df_totales_prov, df_mesas):
    """Participación de cada provincia sobre el censo de residentes
    en España (CER), sin el voto exterior (CERA).

    Parte de los totales oficiales del fichero 07, que incluyen el
    CERA, y les resta las filas del CERA del fichero 09 (decisión
    del 01/12/2026: los totales salen de los ficheros 07 y 08).

    df_totales_prov: tabla de leer_totales_provincia.
    df_mesas: tabla de leer_mesas.
    """
    # Totales oficiales de cada provincia (CERA incluido).
    total = df_totales_prov[["provincia", "nombre"] + COLUMNAS_RECUENTO]

    # Filas del CERA: una por provincia.
    cera = df_mesas[df_mesas["es_cera"]][["provincia"] + COLUMNAS_RECUENTO]

    # Una fila por provincia con las dos versiones de cada columna.
    tabla = total.merge(
        cera, on="provincia", how="left", suffixes=("_total", "_cera")
    )

    # Votantes = blancos + nulos + votos a candidaturas.
    for parte in ["total", "cera"]:
        tabla["votantes_" + parte] = (
            tabla["votos_blanco_" + parte]
            + tabla["votos_nulos_" + parte]
            + tabla["votos_candidaturas_" + parte]
        )

    # Residentes en España = total menos CERA.
    tabla["censo_cer"] = (
        tabla["censo_escrutinio_total"] - tabla["censo_escrutinio_cera"]
    )
    tabla["votantes_cer"] = tabla["votantes_total"] - tabla["votantes_cera"]
    tabla["participacion_cer"] = participacion(
        tabla["votantes_cer"], tabla["censo_cer"]
    )

    return tabla[[
        "provincia", "nombre",
        "censo_escrutinio_total", "votantes_total",
        "censo_escrutinio_cera", "votantes_cera",
        "censo_cer", "votantes_cer", "participacion_cer",
    ]]


def indices_provincias(df_votos_prov):
    """Número efectivo de partidos (votos y escaños) e índice de
    Gallagher de cada provincia.

    df_votos_prov: tabla de leer_votos_provincia (fichero 08), con
    los votos y los escaños oficiales (columna candidatos) de cada
    candidatura en cada provincia.

    Los porcentajes se calculan sobre la suma de los votos a
    candidaturas, sin votos en blanco (criterio de Gallagher, ver
    docs/fuentes.md).
    """
    filas = []
    # groupby("provincia") parte la tabla en un trozo por provincia.
    # En cada vuelta, cod_prov es el código ("45") y df_prov las filas
    # de esa provincia (una por candidatura).
    for cod_prov, df_prov in df_votos_prov.groupby("provincia"):
        # .tolist() convierte una columna en una lista de Python,
        # que es lo que esperan las funciones de basicos.py.
        votos = df_prov["votos"].tolist()
        escanos = df_prov["candidatos"].tolist()
        filas.append({
            "provincia": cod_prov,
            "nep_votos": numero_efectivo(votos),
            "nep_escanos": numero_efectivo(escanos),
            "gallagher": gallagher(votos, escanos),
        })
    return pd.DataFrame(filas)


def agregar_nacional(df_votos_prov, df_candidaturas):
    """Votos y escaños de cada candidatura en el total de España.

    Cada candidatura se suma a su cabecera nacional (campo del
    fichero 03): el PSC y el resto de federaciones cuentan como
    PSOE, las listas territoriales de SUMAR como SUMAR, etc.

    Devuelve una fila por cabecera nacional con cod_cand, siglas,
    votos y escanos.
    """
    # Diccionario {código de candidatura: código de su cabecera}.
    a_cabecera = dict(zip(
        df_candidaturas["cod_cand"], df_candidaturas["cabecera_nacional"]
    ))
    # .copy() hace una copia para no modificar la tabla original.
    df = df_votos_prov.copy()
    # .map(diccionario) cambia cada código por su valor en el
    # diccionario: "000047" (PSC) pasa a "000002" (PSOE).
    df["cod_cand"] = df["cod_cand"].map(a_cabecera)

    # Suma de votos y escaños de todas las filas con la misma
    # cabecera, en todas las provincias.
    nacional = df.groupby("cod_cand", as_index=False)[
        ["votos", "candidatos"]
    ].sum()
    nacional = nacional.rename(columns={"candidatos": "escanos"})

    # Siglas de la cabecera, para poder leer la tabla.
    nacional = nacional.merge(
        df_candidaturas[["cod_cand", "siglas"]], on="cod_cand", how="left"
    )
    return nacional[["cod_cand", "siglas", "votos", "escanos"]]


def indices_nacionales(df_nacional):
    """Número efectivo de partidos e índice de Gallagher de España.

    df_nacional: tabla de agregar_nacional.
    Devuelve un diccionario con nep_votos, nep_escanos y gallagher.
    """
    votos = df_nacional["votos"].tolist()
    escanos = df_nacional["escanos"].tolist()
    return {
        "nep_votos": numero_efectivo(votos),
        "nep_escanos": numero_efectivo(escanos),
        "gallagher": gallagher(votos, escanos),
    }
