"""Comprobaciones de los ficheros de resultados electorales de Interior.

Cada función devuelve una tabla con las diferencias encontradas.
Si la tabla está vacía, la comprobación se supera.

- Comprobación 1: cada línea mide lo que dice el diseño de registro.
- Comprobación 2: en cada mesa, los votos del fichero 10 suman el
  campo votos_candidaturas del fichero 09.
- Comprobación 3: la suma de las mesas de cada provincia (CERA
  incluido) coincide con los totales provinciales (ficheros 07 y 08).
"""

import pandas as pd

from estudio.leer.interior import LONGITUD_LINEA, leer_lineas

# Columnas del fichero 09 que se comparan con los totales del 07.
COLUMNAS_TOTALES = [
    "censo_escrutinio", "votos_blanco", "votos_nulos", "votos_candidaturas",
]


def comprobar_longitudes(ruta_zip):
    """Comprobación 1: líneas que no miden lo que dice el diseño de registro.

    Devuelve una tabla con el tipo de fichero, la longitud esperada,
    la longitud encontrada y cuántas líneas la tienen.
    """
    filas = []
    for tipo, esperada in LONGITUD_LINEA.items():
        longitudes = pd.Series(
            [len(linea) for linea in leer_lineas(ruta_zip, tipo)]
        )
        # Cuántas líneas hay de cada longitud distinta de la esperada.
        conteo = longitudes[longitudes != esperada].value_counts()
        for longitud, n in conteo.items():
            filas.append({
                "tipo_fichero": tipo,
                "esperada": esperada,
                "encontrada": longitud,
                "lineas": n,
            })
    return pd.DataFrame(
        filas, columns=["tipo_fichero", "esperada", "encontrada", "lineas"]
    )


def comprobar_mesas_votos(df_mesas, df_votos):
    """Comprobación 2: mesas cuyo total del fichero 09 no coincide con
    la suma de sus votos del fichero 10, o que faltan en uno de los dos.

    df_mesas: tabla de leer_mesas. df_votos: tabla de leer_votos.
    """
    suma_votos = df_votos.groupby("id_mesa", as_index=False)["votos"].sum()
    comparacion = df_mesas[["id_mesa", "votos_candidaturas"]].merge(
        suma_votos, on="id_mesa", how="outer", indicator=True
    )
    # Una mesa es problemática si no está en las dos tablas
    # o si los votos no coinciden.
    falta = comparacion["_merge"] != "both"
    distinta = comparacion["votos_candidaturas"] != comparacion["votos"]
    return comparacion[falta | distinta].reset_index(drop=True)


def comprobar_votos_provincia(df_votos, df_votos_prov):
    """Comprobación 3a: combinaciones provincia-candidatura en las que la
    suma de las mesas no coincide con el total provincial (fichero 08).

    df_votos: tabla de leer_votos. df_votos_prov: tabla de
    leer_votos_provincia.
    """
    suma_mesas = df_votos.groupby(
        ["provincia", "cod_cand"], as_index=False
    )["votos"].sum()
    comparacion = df_votos_prov[["provincia", "cod_cand", "votos"]].merge(
        suma_mesas,
        on=["provincia", "cod_cand"],
        how="outer",
        indicator=True,
        suffixes=("_oficial", "_mesas"),
    )
    comparacion["diferencia"] = (
        comparacion["votos_mesas"] - comparacion["votos_oficial"]
    )
    falta = comparacion["_merge"] != "both"
    distinta = comparacion["diferencia"] != 0
    return comparacion[falta | distinta].reset_index(drop=True)


def comprobar_totales_provincia(df_mesas, df_totales_prov):
    """Comprobación 3b: provincias y columnas en las que la suma de las
    mesas no coincide con el total provincial (fichero 07).

    Devuelve una fila por provincia y columna distinta, con el valor
    oficial, el de las mesas y la diferencia.

    df_mesas: tabla de leer_mesas. df_totales_prov: tabla de
    leer_totales_provincia.
    """
    suma_mesas = df_mesas.groupby("provincia", as_index=False)[
        COLUMNAS_TOTALES
    ].sum()
    comparacion = df_totales_prov[["provincia"] + COLUMNAS_TOTALES].merge(
        suma_mesas, on="provincia", how="outer",
        suffixes=("_oficial", "_mesas"),
    )
    filas = []
    for col in COLUMNAS_TOTALES:
        oficial = comparacion[col + "_oficial"]
        mesas = comparacion[col + "_mesas"]
        distintas = comparacion[oficial != mesas]
        for _, fila in distintas.iterrows():
            filas.append({
                "provincia": fila["provincia"],
                "columna": col,
                "oficial": fila[col + "_oficial"],
                "mesas": fila[col + "_mesas"],
                "diferencia": fila[col + "_mesas"] - fila[col + "_oficial"],
            })
    return pd.DataFrame(
        filas,
        columns=["provincia", "columna", "oficial", "mesas", "diferencia"],
    )
