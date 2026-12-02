"""Comparación de la matriz de transferencias de lphom con la del CIS.

Decisión del 02/12/2026 (puntos 7 y 8 de la entrada de la inferencia
ecológica 2019→2023): para cada opción de 2019, reparto de sus votantes
en 2023 según lphom y según el CIS; resumen = media de las diferencias
absolutas en puntos, ponderada por el tamaño de cada opción de 2019.
"""

import pandas as pd

# Códigos del CIS 3420 -> categorías de la matriz (decisión, punto 8).
CIS_2019 = {
    2: "PP", 1: "PSOE", 3: "VOX",
    4: "IZQUIERDA", 903: "IZQUIERDA", 1202: "IZQUIERDA", 7: "IZQUIERDA",
    1001: "IZQUIERDA",
    5: "CS",
    901: "TERRITORIAL", 902: "TERRITORIAL", 904: "TERRITORIAL",
    1601: "TERRITORIAL", 1602: "TERRITORIAL", 1501: "TERRITORIAL",
    501: "TERRITORIAL", 1201: "TERRITORIAL", 601: "TERRITORIAL",
    202: "TERRITORIAL",
    6: "OTROS", 8995: "OTROS",
    8996: "BLANCO_NULO", 9977: "BLANCO_NULO",
    9997: "ABSTENCION",
    9995: "NET_ENTRIES", 9996: "NET_ENTRIES",
}
CIS_2023 = {
    2: "PP", 1: "PSOE", 3: "VOX", 21: "IZQUIERDA",
    901: "TERRITORIAL", 902: "TERRITORIAL", 1602: "TERRITORIAL",
    1601: "TERRITORIAL", 1201: "TERRITORIAL", 503: "TERRITORIAL",
    1501: "TERRITORIAL",
    6: "OTROS", 8995: "OTROS",
    8996: "BLANCO_NULO", 9977: "BLANCO_NULO",
    9997: "ABSTENCION",
}


def matriz_cis(df_cis):
    """Matriz de transferencias declarada en el CIS, ponderada con PESO.

    df_cis: tabla de leer_3420. Las entrevistas con «no recuerda» o «no
    contesta» (o cualquier código fuera de las tablas) en alguna de las
    dos preguntas quedan fuera.

    Devuelve (proporciones, n): proporciones por fila (cada fila suma 1)
    y el número de entrevistas sin ponderar de cada fila.
    """
    df = df_cis.copy()
    df["origen"] = df["recuerdo_2019"].map(CIS_2019)
    df["destino"] = df["voto_2023"].map(CIS_2023)
    df = df.dropna(subset=["origen", "destino"])
    # Suma de pesos por origen y destino: tabla cruzada ponderada.
    pesos = df.pivot_table(
        index="origen", columns="destino", values="peso",
        aggfunc="sum", fill_value=0,
    )
    proporciones = pesos.div(pesos.sum(axis=1), axis=0)
    n = df.groupby("origen").size()
    return proporciones, n


def comparar(prop_lphom, votos_lphom, prop_cis):
    """Diferencias entre lphom y el CIS, en puntos porcentuales.

    prop_lphom, votos_lphom: matrices de ejecutar_lphom.
    prop_cis: proporciones de matriz_cis.

    La columna de bajas del censo (NET_EXITS) no existe en una encuesta:
    se quita y las filas de lphom se vuelven a normalizar para que sumen 1.

    Devuelve (diferencias, resumen): la matriz de diferencias (lphom
    menos CIS, en puntos) y la media de sus valores absolutos ponderada
    por los votos de cada opción de 2019 según lphom.
    """
    lp = prop_lphom.drop(columns=["NET_EXITS"], errors="ignore")
    lp = lp.div(lp.sum(axis=1), axis=0)
    votos = votos_lphom.drop(columns=["NET_EXITS"], errors="ignore").sum(axis=1)

    # Mismas filas y columnas en las dos (las que existen en ambas).
    filas = lp.index.intersection(prop_cis.index)
    columnas = lp.columns.intersection(prop_cis.columns)
    lp = lp.loc[filas, columnas]
    cis = prop_cis.loc[filas, columnas]

    diferencias = (lp - cis) * 100
    media_fila = diferencias.abs().mean(axis=1)
    peso_fila = votos.loc[filas] / votos.loc[filas].sum()
    resumen = (media_fila * peso_fila).sum()
    return diferencias, resumen
