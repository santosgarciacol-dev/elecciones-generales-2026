"""Lectura de los microdatos del CIS (ficheros DA en ancho fijo).

Origen de los datos: Centro de Investigaciones Sociológicas. Las
posiciones de cada variable salen del fichero de sintaxis de SPSS que
viene en el ZIP (ES + número de estudio, línea DATA LIST).
"""

import io
import zipfile

import pandas as pd

# Estudio 3420 (postelectoral de las generales de julio de 2023).
# Posiciones del DATA LIST de ES3420, pasadas a tuplas de Python
# (empiezan en 0 y el final no se incluye): "PROV 17-18" -> (16, 18).
CAMPOS_3420 = {
    "PROV": (16, 18),            # provincia, código INE sin cero inicial
    "PARTICIPACIONG1": (50, 51), # participación en 2023 (P.6)
    "RECUERDO1": (59, 63),       # voto en 2023, variable derivada
    "RECUERDO": (413, 417),      # recuerdo de voto de noviembre de 2019
    "PESO": (421, 428),          # ponderación, con coma decimal
}


def leer_3420(ruta_zip):
    """Variables del estudio 3420 que usa la validación de 2019→2023.

    Devuelve una tabla con una fila por entrevista: provincia (texto de
    dos cifras, como en Interior), voto_2023 y recuerdo_2019 (códigos
    del CIS, enteros) y peso (número con decimales).
    """
    with zipfile.ZipFile(ruta_zip) as z:
        texto = z.read("DA3420").decode("ISO-8859-1")
    df = pd.read_fwf(
        io.StringIO(texto),
        colspecs=list(CAMPOS_3420.values()),
        names=list(CAMPOS_3420.keys()),
        dtype=str,
        header=None,
    )
    return pd.DataFrame({
        # .str.zfill(2) añade ceros a la izquierda: "4" -> "04".
        "provincia": df["PROV"].str.strip().str.zfill(2),
        "voto_2023": df["RECUERDO1"].astype(int),
        "recuerdo_2019": df["RECUERDO"].astype(int),
        # El peso viene con coma decimal ("1,41998"): se cambia por punto.
        "peso": df["PESO"].str.replace(",", ".").astype(float),
    })


# Estudio 3584 (preelectoral de las generales de noviembre de 2026).
# Posiciones del DATA LIST de ES3584 (decisión del 02/12/2026, H10).
# P6: PROBPARTIDOS_1 a PROBPARTIDOS_26, dos cifras cada una, desde la
# posición 60 ("PROBPARTIDOS_1 60-61" -> (59, 61)).
CAMPOS_3584 = {
    "PROV": (17, 19),
    "EDADEXACTA": (31, 34),
    "PESO": (401, 409),
    # H1 (decisión del 02/12/2026): intención de voto en 2026 ("48-51")
    # y participación + recuerdo de voto de 2023 ("390-393").
    "INTENCIONG": (47, 51),
    "RECUERDO": (389, 393),
}
for _k in range(1, 27):
    _inicio = 59 + 2 * (_k - 1)
    CAMPOS_3584[f"PROBPARTIDOS_{_k}"] = (_inicio, _inicio + 2)


def leer_3584(ruta_zip):
    """Variables del estudio 3584 que usa H10.

    Devuelve una tabla con una fila por entrevista: provincia (dos
    cifras), edad (entero), peso (número con decimales) y las 26
    columnas PROBPARTIDOS_1 ... PROBPARTIDOS_26 como enteros, con los
    códigos del CIS sin cambiar (0 a 10 nota, 96 no procede, 97 no
    conoce, 98 no sabe, 99 no contesta).
    """
    with zipfile.ZipFile(ruta_zip) as z:
        texto = z.read("DA3584").decode("ISO-8859-1")
    df = pd.read_fwf(
        io.StringIO(texto),
        colspecs=list(CAMPOS_3584.values()),
        names=list(CAMPOS_3584.keys()),
        dtype=str,
        header=None,
    )
    salida = pd.DataFrame({
        "provincia": df["PROV"].str.strip().str.zfill(2),
        "edad": df["EDADEXACTA"].astype(int),
        # Coma decimal, como en el 3420.
        "peso": df["PESO"].str.replace(",", ".").astype(float),
    })
    for k in range(1, 27):
        salida[f"PROBPARTIDOS_{k}"] = df[f"PROBPARTIDOS_{k}"].astype(int)
    # Códigos del CIS sin cambiar (3 = Vox; 9997 = no votaría / no votó...).
    salida["intencion"] = df["INTENCIONG"].astype(int)
    salida["recuerdo"] = df["RECUERDO"].astype(int)
    return salida
