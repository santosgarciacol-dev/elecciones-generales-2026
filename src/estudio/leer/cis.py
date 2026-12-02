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
