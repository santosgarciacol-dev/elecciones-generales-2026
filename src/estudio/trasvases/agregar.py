"""Votos de cada unidad armonizada por categoría: la entrada de lphom.

Para cada elección se construye una tabla con una fila por unidad
territorial y una columna por categoría (PP, PSOE, ..., BLANCO_NULO,
ABSTENCION). La suma de cada fila es el censo de la unidad.
"""

import pandas as pd


def votos_por_unidad(df_mesas, df_votos, categoria_de, df_unidades, momento):
    """Tabla unidad x categoría de una elección.

    df_mesas, df_votos: tablas de leer_mesas y leer_votos.
    categoria_de: diccionario {cod_cand: categoría} de
        categorias_candidaturas.
    df_unidades: tabla de armonizar.unidades.
    momento: "antes" o "despues", la elección dentro de df_unidades.
    """
    # Unidad de cada sección en esta elección, como diccionario.
    u = df_unidades[df_unidades["momento"] == momento]
    a_unidad = dict(zip(u["seccion_ine"], u["unidad"]))

    # Sin el CERA: no tiene sección.
    mesas = df_mesas[~df_mesas["es_cera"]].copy()
    votos = df_votos[~df_votos["es_cera"]].copy()

    # 1. Votos a candidaturas: cada fila de votos (mesa x candidatura)
    #    recibe su unidad (a través de la sección de su mesa) y su
    #    categoría, y se suma por unidad y categoría.
    seccion_de_mesa = dict(zip(mesas["id_mesa"], mesas["seccion_ine"]))
    votos["unidad"] = votos["id_mesa"].map(seccion_de_mesa).map(a_unidad)
    votos["categoria"] = votos["cod_cand"].map(categoria_de)
    # pivot_table pone las categorías como columnas y suma los votos;
    # fill_value=0 rellena las categorías sin votos en una unidad.
    tabla = votos.pivot_table(
        index="unidad", columns="categoria", values="votos",
        aggfunc="sum", fill_value=0,
    )

    # 2. Blancos, nulos, censo y abstención, desde las mesas.
    mesas["unidad"] = mesas["seccion_ine"].map(a_unidad)
    por_unidad = mesas.groupby("unidad")[
        ["censo_escrutinio", "votos_blanco", "votos_nulos", "votos_candidaturas"]
    ].sum()
    tabla["BLANCO_NULO"] = por_unidad["votos_blanco"] + por_unidad["votos_nulos"]
    votantes = (
        por_unidad["votos_blanco"] + por_unidad["votos_nulos"]
        + por_unidad["votos_candidaturas"]
    )
    tabla["ABSTENCION"] = por_unidad["censo_escrutinio"] - votantes

    # Columnas en un orden fijo y las unidades ordenadas.
    tabla.columns.name = None
    return tabla.sort_index()
