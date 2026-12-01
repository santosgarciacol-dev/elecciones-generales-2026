"""Lectura de los ficheros de resultados electorales de Interior.

Los ficheros vienen en un ZIP del área de descargas de Infoelectoral
(por ejemplo, 02202307_MESA.zip), en ancho fijo y con codificación
ISO-8859-1. Las posiciones de cada campo salen del diseño de registro
(FICHEROS.doc, dentro del propio ZIP). Python cuenta desde 0 y sin
incluir el final, así que el campo «3 a 6» del documento es (2, 6).

Origen de los datos: Ministerio del Interior.
"""

import zipfile
from pathlib import Path

import pandas as pd

# ---------------------------------------------------------------------
# Posiciones de los campos de cada tipo de fichero
# ---------------------------------------------------------------------

# Fichero 03: candidaturas.
CAMPOS_03 = {
    "tipo_eleccion":     (0, 2),     # doc. 1-2
    "anio":              (2, 6),     # doc. 3-6
    "mes":               (6, 8),     # doc. 7-8
    "cod_cand":          (8, 14),    # doc. 9-14
    "siglas":            (14, 64),   # doc. 15-64
    "denominacion":      (64, 214),  # doc. 65-214
    "cabecera_prov":     (214, 220), # doc. 215-220
    "cabecera_ccaa":     (220, 226), # doc. 221-226
    "cabecera_nacional": (226, 232), # doc. 227-232
}

# Fichero 07: datos generales de ámbito superior al municipio
# (provincia, comunidad autónoma y España).
CAMPOS_07 = {
    "tipo_eleccion":      (0, 2),     # doc. 1-2
    "anio":               (2, 6),     # doc. 3-6
    "mes":                (6, 8),     # doc. 7-8
    "vuelta":             (8, 9),     # doc. 9
    "ccaa":               (9, 11),    # doc. 10-11
    "provincia":          (11, 13),   # doc. 12-13
    "distrito":           (13, 14),   # doc. 14
    "nombre":             (14, 64),   # doc. 15-64
    "poblacion":          (64, 72),   # doc. 65-72
    "num_mesas":          (72, 77),   # doc. 73-77
    "censo_ine":          (77, 85),   # doc. 78-85
    "censo_escrutinio":   (85, 93),   # doc. 86-93
    "censo_cere":         (93, 101),  # doc. 94-101
    "votantes_cere":      (101, 109), # doc. 102-109
    "votantes_avance1":   (109, 117), # doc. 110-117
    "votantes_avance2":   (117, 125), # doc. 118-125
    "votos_blanco":       (125, 133), # doc. 126-133
    "votos_nulos":        (133, 141), # doc. 134-141
    "votos_candidaturas": (141, 149), # doc. 142-149
    "escanos":            (149, 155), # doc. 150-155
    "votos_si":           (155, 163), # doc. 156-163
    "votos_no":           (163, 171), # doc. 164-171
    "datos_oficiales":    (171, 172), # doc. 172
}

# Fichero 08: votos de cada candidatura en ámbitos superiores
# al municipio.
CAMPOS_08 = {
    "tipo_eleccion": (0, 2),    # doc. 1-2
    "anio":          (2, 6),    # doc. 3-6
    "mes":           (6, 8),    # doc. 7-8
    "vuelta":        (8, 9),    # doc. 9
    "ccaa":          (9, 11),   # doc. 10-11
    "provincia":     (11, 13),  # doc. 12-13
    "distrito":      (13, 14),  # doc. 14
    "cod_cand":      (14, 20),  # doc. 15-20
    "votos":         (20, 28),  # doc. 21-28
    "candidatos":    (28, 33),  # doc. 29-33
}

# Fichero 09: datos generales de cada mesa (y del CERA).
CAMPOS_09 = {
    "tipo_eleccion":      (0, 2),     # doc. 1-2
    "anio":               (2, 6),     # doc. 3-6
    "mes":                (6, 8),     # doc. 7-8
    "vuelta":             (8, 9),     # doc. 9
    "ccaa":               (9, 11),    # doc. 10-11
    "provincia":          (11, 13),   # doc. 12-13
    "municipio":          (13, 16),   # doc. 14-16
    "distrito":           (16, 18),   # doc. 17-18
    "seccion":            (18, 22),   # doc. 19-22
    "mesa":               (22, 23),   # doc. 23
    "censo_ine":          (23, 30),   # doc. 24-30
    "censo_escrutinio":   (30, 37),   # doc. 31-37
    "censo_cere":         (37, 44),   # doc. 38-44
    "votantes_cere":      (44, 51),   # doc. 45-51
    "votantes_avance1":   (51, 58),   # doc. 52-58
    "votantes_avance2":   (58, 65),   # doc. 59-65
    "votos_blanco":       (65, 72),   # doc. 66-72
    "votos_nulos":        (72, 79),   # doc. 73-79
    "votos_candidaturas": (79, 86),   # doc. 80-86
    "votos_si":           (86, 93),   # doc. 87-93
    "votos_no":           (93, 100),  # doc. 94-100
    "datos_oficiales":    (100, 101), # doc. 101
}

# Fichero 10: votos de cada candidatura en cada mesa (y en el CERA).
CAMPOS_10 = {
    "tipo_eleccion": (0, 2),    # doc. 1-2
    "anio":          (2, 6),    # doc. 3-6
    "mes":           (6, 8),    # doc. 7-8
    "vuelta":        (8, 9),    # doc. 9
    "ccaa":          (9, 11),   # doc. 10-11
    "provincia":     (11, 13),  # doc. 12-13
    "municipio":     (13, 16),  # doc. 14-16
    "distrito":      (16, 18),  # doc. 17-18
    "seccion":       (18, 22),  # doc. 19-22
    "mesa":          (22, 23),  # doc. 23
    "cod_cand":      (23, 29),  # doc. 24-29
    "votos":         (29, 36),  # doc. 30-36
}

# Longitud de cada línea según el diseño de registro: es el final
# del último campo de cada fichero.
LONGITUD_LINEA = {
    "03": 232,
    "07": 172,
    "08": 33,
    "09": 101,
    "10": 36,
}

# Columnas del fichero 09 que son cantidades (se convierten a número).
COLUMNAS_NUMERICAS_09 = [
    "censo_ine", "censo_escrutinio", "censo_cere", "votantes_cere",
    "votantes_avance1", "votantes_avance2", "votos_blanco",
    "votos_nulos", "votos_candidaturas", "votos_si", "votos_no",
]

# Columnas del fichero 07 que son cantidades.
COLUMNAS_NUMERICAS_07 = [
    "poblacion", "num_mesas", "censo_ine", "censo_escrutinio",
    "censo_cere", "votantes_cere", "votantes_avance1",
    "votantes_avance2", "votos_blanco", "votos_nulos",
    "votos_candidaturas", "escanos", "votos_si", "votos_no",
]

# Código de municipio del voto de los residentes en el extranjero.
MUNICIPIO_CERA = "999"

# Código de provincia de los totales autonómicos y nacionales. En los
# ficheros de mesa (09 y 10) son los totales del CERA: repiten los
# votos del CERA de cada provincia, así que se eliminan.
PROVINCIA_TOTALES = "99"


# ---------------------------------------------------------------------
# Lectura básica
# ---------------------------------------------------------------------

def nombre_dat(ruta_zip, tipo_fichero):
    """Devuelve el nombre del .DAT de un tipo dentro de un ZIP de Interior.

    El ZIP se llama, por ejemplo, 02202307_MESA.zip:
    tipo de elección (02), año (2023) y mes (07).
    El .DAT se llama tipo de fichero + elección + año (2 cifras) + mes:
    "09" + "02" + "23" + "07" -> "09022307.DAT".
    """
    nombre = Path(ruta_zip).name
    return tipo_fichero + nombre[0:2] + nombre[4:8] + ".DAT"


def leer_lineas(ruta_zip, tipo_fichero):
    """Lee un .DAT del ZIP como lista de líneas de texto."""
    with zipfile.ZipFile(ruta_zip, "r") as z:
        texto = z.read(nombre_dat(ruta_zip, tipo_fichero))
    return texto.decode("ISO-8859-1").splitlines()


def leer_dat(ruta_zip, tipo_fichero, campos):
    """Lee un .DAT del ZIP como tabla, con todas las columnas como texto.

    dtype=str conserva los ceros a la izquierda de los códigos ("001").
    delimiter="\\n" impide que read_fwf recorte los espacios, para que
    la sección conserve su cuarto carácter ("001 ").
    """
    with zipfile.ZipFile(ruta_zip, "r") as z:
        with z.open(nombre_dat(ruta_zip, tipo_fichero)) as f:
            return pd.read_fwf(
                f,
                colspecs=list(campos.values()),
                names=list(campos.keys()),
                dtype=str,
                delimiter="\n",
                encoding="ISO-8859-1",
            )


# ---------------------------------------------------------------------
# Tablas limpias
# ---------------------------------------------------------------------

def _anadir_ids(df):
    """Añade es_cera e id_mesa a una tabla de mesas o de votos por mesa.

    El guion bajo inicial (_anadir_ids) indica que es una función
    auxiliar, de uso interno de este módulo.
    """
    df["es_cera"] = df["municipio"] == MUNICIPIO_CERA
    # id_mesa: provincia + municipio + distrito + sección + mesa.
    # Ejemplo: "04" + "001" + "01" + "001 " + "A" -> "0400101001 A".
    df["id_mesa"] = (
        df["provincia"] + df["municipio"] + df["distrito"]
        + df["seccion"] + df["mesa"]
    )
    return df


def leer_mesas(ruta_zip):
    """Tabla de mesas (fichero 09): una fila por mesa y una por el CERA
    de cada provincia.

    Elimina los totales del CERA (provincia 99), marca el CERA,
    convierte las cantidades a número y añade id_mesa y seccion_ine.
    """
    df = leer_dat(ruta_zip, "09", CAMPOS_09)
    df = df[df["provincia"] != PROVINCIA_TOTALES].copy()
    df[COLUMNAS_NUMERICAS_09] = df[COLUMNAS_NUMERICAS_09].astype(int)
    df = _anadir_ids(df)
    # seccion_ine: código de sección del INE (10 caracteres).
    # Las filas del CERA no tienen sección: se quedan vacías.
    df["seccion_ine"] = (
        df["provincia"] + df["municipio"] + df["distrito"]
        + df["seccion"].str[:3]
    ).where(~df["es_cera"])
    return df


def leer_votos(ruta_zip):
    """Tabla de votos (fichero 10): una fila por mesa y candidatura.

    Elimina los totales del CERA (provincia 99), marca el CERA,
    convierte los votos a número y añade id_mesa.
    """
    df = leer_dat(ruta_zip, "10", CAMPOS_10)
    df = df[df["provincia"] != PROVINCIA_TOTALES].copy()
    df["votos"] = df["votos"].astype(int)
    df = _anadir_ids(df)
    return df


def leer_candidaturas(ruta_zip):
    """Tabla de candidaturas (fichero 03): una fila por candidatura.

    Quita los espacios de relleno de las siglas y la denominación.
    """
    df = leer_dat(ruta_zip, "03", CAMPOS_03)
    for col in ["siglas", "denominacion"]:
        df[col] = df[col].str.strip()
    return df


def leer_totales_provincia(ruta_zip):
    """Totales oficiales de cada provincia (fichero 07): una fila por
    provincia, con censo, blancos, nulos, votos a candidaturas y escaños.

    Las filas de total provincial son las de provincia distinta de 99
    y distrito "9".
    """
    df = leer_dat(ruta_zip, "07", CAMPOS_07)
    es_total_prov = (
        (df["provincia"] != PROVINCIA_TOTALES) & (df["distrito"] == "9")
    )
    df = df[es_total_prov].copy()
    df[COLUMNAS_NUMERICAS_07] = df[COLUMNAS_NUMERICAS_07].astype(int)
    df["nombre"] = df["nombre"].str.strip()
    return df


def leer_votos_provincia(ruta_zip):
    """Votos oficiales de cada candidatura en cada provincia (fichero 08):
    una fila por provincia y candidatura.
    """
    df = leer_dat(ruta_zip, "08", CAMPOS_08)
    es_total_prov = (
        (df["provincia"] != PROVINCIA_TOTALES) & (df["distrito"] == "9")
    )
    df = df[es_total_prov].copy()
    df["votos"] = df["votos"].astype(int)
    df["candidatos"] = df["candidatos"].astype(int)
    return df
