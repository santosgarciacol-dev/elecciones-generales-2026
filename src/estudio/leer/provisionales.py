"""Lectura de los resultados provisionales de la web oficial de Interior.

La web de resultados de la noche electoral sirve respuestas JSON sin
documentar (`/backend-difu/...`). Cada cifra viene en pareja: provisional
(`pro`) y definitiva (`def`). Según la regla de provisionales y
definitivos (docs/decisiones.md, 02/12/2026) se usa `pro`.

Origen de los datos: Ministerio del Interior. Todas las cifras derivadas
llevan la etiqueta «provisional» y la fecha de descarga.
"""

import gzip
import json
from pathlib import Path

import pandas as pd


def leer_json(ruta):
    """Lee una respuesta de la web, comprimida con gzip o en texto."""
    contenido = Path(ruta).read_bytes()
    # Los ficheros gzip empiezan por los bytes 1f 8b.
    if contenido[:2] == b"\x1f\x8b":
        contenido = gzip.decompress(contenido)
    return json.loads(contenido.decode("utf-8"))


def candidaturas(ruta_candidaturas, eleccion=2, convocatoria="11-26"):
    """Tabla de candidaturas de la web (getPartidosColorAgrup), sin votos.

    Devuelve una fila por código de partido de la web con sus siglas, su
    nombre y su agrupación nacional (la candidatura de la que forma parte
    en el total de España: el PSC, por ejemplo, en la del PSOE).
    eleccion: 2 = Congreso. convocatoria: "11-26" o "07-23".
    """
    datos = leer_json(ruta_candidaturas)
    bloque = next(e for e in datos["elecciones"] if e["eleccion"] == eleccion)
    partidos = bloque["convocatoria"][convocatoria]["partidos"]
    return pd.DataFrame([
        {"codigo": codigo, "siglas": p["siglas"], "nombre": p["nombre"],
         "agrupacion": p["agrupacion"]}
        for codigo, p in partidos.items()
    ])


def resumen_ambito(datos):
    """Totales de un ámbito (España, comunidad o provincia).

    datos: respuesta de getScopeData ya leída con leer_json.
    Devuelve un diccionario con el código, el nombre, el nivel, el censo
    (INE y de la noche, sin CERA), el porcentaje de mesas escrutadas y
    los votos totales, en blanco, nulos y a candidaturas (provisionales).
    """
    ambito = datos["scope"]
    e = ambito["escrutinio"]
    return {
        "codigo": ambito["codigo"],
        "nombre": ambito["nombre"],
        "nivel": ambito["nivel"],
        "censo_ine": ambito["censoINE"],
        "censo_noche": ambito["censoNoche"],
        "mesas_escrutadas_pct": e["porcMesasEscrutadas"]["pro"],
        "votantes": e["votosTotales"]["pro"],
        "votos_blanco": e["votosBlancos"]["pro"],
        "votos_nulos": e["votosNulos"]["pro"],
        "votos_candidaturas": e["votosPartidos"]["pro"],
    }


def partidos_ambito(datos):
    """Votos y escaños provisionales de cada candidatura de un ámbito.

    Devuelve una tabla con codigo (de la web), votos y escanos.
    """
    filas = []
    for p in datos["scope"]["escrutinio"]["partidos"]:
        filas.append({
            "codigo": p["codigo"],
            "votos": p["votos"]["pro"],
            "escanos": p["cargos"]["pro"],
        })
    tabla = pd.DataFrame(filas)
    # La web rellena la lista con filas de código "00", sin votos ni
    # escaños. Se quitan, pero solo si de verdad están vacías.
    vacias = tabla["codigo"] == "00"
    if (tabla.loc[vacias, ["votos", "escanos"]] != 0).any().any():
        raise ValueError("Hay filas con código '00' que tienen votos o escaños")
    return tabla[~vacias].reset_index(drop=True)


def votos_por_agrupacion(datos, tabla_candidaturas):
    """Votos y escaños de un ámbito sumados por agrupación nacional.

    Devuelve una tabla con agrupacion, siglas (de la candidatura cabecera
    de la agrupación), votos y escanos.
    """
    p = partidos_ambito(datos).merge(
        tabla_candidaturas[["codigo", "agrupacion"]], on="codigo", how="left"
    )
    if p["agrupacion"].isna().any():
        faltan = p.loc[p["agrupacion"].isna(), "codigo"].tolist()
        raise ValueError(f"Códigos sin agrupación en la lista de candidaturas: {faltan}")
    suma = p.groupby("agrupacion", as_index=False)[["votos", "escanos"]].sum()
    # Siglas de la agrupación: las de la candidatura cuyo código coincide
    # con el de la agrupación (la cabecera).
    cabecera = tabla_candidaturas.set_index("codigo")["siglas"]
    suma["siglas"] = suma["agrupacion"].map(cabecera)
    return suma[["agrupacion", "siglas", "votos", "escanos"]]
