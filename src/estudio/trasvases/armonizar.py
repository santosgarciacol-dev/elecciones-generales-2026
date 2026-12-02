"""Armonización de las secciones censales entre dos elecciones.

El seccionado cambia de un año a otro: hay secciones que se parten, se
fusionan o cambian de límites. Para comparar dos elecciones hacen falta
unidades territoriales que sean las mismas en las dos.

Regla (decisión del 02/12/2026):

1. Una sección es unidad propia si existe en las dos elecciones y su
   censo cambia como mucho el umbral (20 %).
2. Las demás se agrupan en una unidad «resto del distrito» (provincia,
   municipio y distrito censal).
3. Si un resto de distrito no cumple a su vez el umbral (o solo existe
   en una elección), sus secciones pasan a un «resto del municipio».

Los códigos de sección son los de seccion_ine (10 caracteres):
provincia (2), municipio (3), distrito (2) y sección (3).
"""

import pandas as pd

UMBRAL = 0.20


def censo_por_seccion(df_mesas):
    """Censo de cada sección, sin las filas del CERA.

    df_mesas: tabla de leer_mesas. Devuelve una serie de pandas
    (índice = seccion_ine, valor = censo).
    """
    reales = df_mesas[~df_mesas["es_cera"]]
    return reales.groupby("seccion_ine")["censo_escrutinio"].sum()


def _cumple(censo_antes, censo_despues, umbral):
    """True si la unidad existe en las dos elecciones y su censo cambia
    como mucho el umbral. Recibe dos series alineadas por índice."""
    # Si falta en una de las dos, el valor es NaN y la comparación da
    # False, así que la unidad no cumple.
    cambio = (censo_despues / censo_antes - 1).abs()
    return cambio <= umbral


def unidades(censo_antes, censo_despues, umbral=UMBRAL):
    """Unidad armonizada de cada sección de las dos elecciones.

    censo_antes, censo_despues: series de censo_por_seccion.
    Devuelve una tabla con una fila por sección y elección:
    columnas seccion_ine, momento ("antes"/"despues") y unidad.
    El código de unidad dice de qué tipo es: "S" + sección,
    "D" + distrito (resto del distrito) o "M" + municipio.
    """
    # Una tabla con las dos columnas de censo, alineadas por sección.
    # Las secciones que solo están en una elección quedan con NaN en
    # la otra.
    censo = pd.concat({"antes": censo_antes, "despues": censo_despues}, axis=1)

    # Paso 1: secciones que son unidad propia.
    propia = _cumple(censo["antes"], censo["despues"], umbral)
    unidad = pd.Series("S" + censo.index, index=censo.index)

    # Paso 2: el resto, al distrito. seccion_ine[:7] = provincia +
    # municipio + distrito.
    resto = ~propia
    unidad[resto] = "D" + censo.index[resto].str[:7]

    # Paso 3: los restos de distrito que no cumplen, al municipio.
    # Se suma el censo de cada resto de distrito en las dos elecciones.
    distritos = censo[resto].groupby(unidad[resto]).sum(min_count=1)
    distritos_mal = distritos.index[
        ~_cumple(distritos["antes"], distritos["despues"], umbral)
    ]
    al_municipio = unidad.isin(distritos_mal)
    unidad[al_municipio] = "M" + censo.index[al_municipio].str[:5]

    # Paso 4: un resto de municipio que solo existe en una elección
    # (por ejemplo, una sección nueva en 2023 en un municipio cuyas
    # secciones de 2019 eran todas unidad propia) no se puede comparar.
    # En ese caso, todas las secciones del municipio forman una unidad.
    restos_m = censo[al_municipio].groupby(unidad[al_municipio]).sum(min_count=1)
    incompletos = restos_m.index[restos_m.isna().any(axis=1)]
    municipios = incompletos.str[1:]
    todo_el_municipio = censo.index.str[:5].isin(municipios)
    unidad[todo_el_municipio] = "M" + censo.index[todo_el_municipio].str[:5]

    # Tabla larga: una fila por sección y momento, solo donde la
    # sección existe en ese momento.
    filas = []
    for momento in ["antes", "despues"]:
        existe = censo[momento].notna()
        filas.append(pd.DataFrame({
            "seccion_ine": censo.index[existe],
            "momento": momento,
            "unidad": unidad[existe].values,
        }))
    return pd.concat(filas, ignore_index=True)
