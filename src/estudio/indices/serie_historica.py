"""Serie histórica de la volatilidad de Pedersen nacional (H9).

Calcula la volatilidad de cada par de elecciones generales seguidas,
de 1977-1979 a 2019N-2023, con los votos nacionales de Interior y una
tabla de equivalencias por par (datos/equivalencias/). Añade la fila de
2023-2026, ya calculada con los resultados provisionales.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.indices.serie_historica

Escribe datos/procesados/serie_historica/volatilidad.csv, con una fila
por par y versión:
- a: versión estricta (las coaliciones nuevas y las escisiones son
  partidos nuevos);
- b: versión de continuación (fusiones y escisiones como continuación,
  regla de Bartolini y Mair que aplica Emanuele);
- b_resto: la versión b con las candidaturas que no están en la tabla
  (menos del 0,1 % en las dos elecciones) juntas en una categoría
  residual, como hace Emanuele. Solo sirve para comparar con él.

Reglas y comparación con Emanuele: docs/decisiones.md (02/12/2026).
"""

# Path sirve para construir rutas de ficheros que funcionan en Windows
# y en Linux.
from pathlib import Path

# pandas es la librería de tablas (DataFrame).
import pandas as pd

# agregar_nacional suma los votos de cada candidatura en toda España.
from estudio.indices.por_territorio import agregar_nacional
# Funciones de la volatilidad: leer la tabla de equivalencias, sumar
# los votos de cada grupo y dividir Pedersen en sus tres componentes.
from estudio.indices.volatilidad import (
    descomponer_volatilidad, leer_equivalencias, votos_por_grupo,
)
# Lectores de los ZIP de Interior: votos por provincia (fichero 08) y
# candidaturas (fichero 03).
from estudio.leer.interior import leer_candidaturas, leer_votos_provincia

# Carpeta raíz del proyecto: tres niveles por encima de este fichero
# (src/estudio/indices/serie_historica.py).
RAIZ = Path(__file__).resolve().parents[3]
# Carpeta con los ZIP de Interior (congreso_AAAAMM/02AAAAMM_MESA.zip).
CARPETA_INTERIOR = RAIZ / "datos" / "originales" / "interior"
# Carpeta con las tablas de equivalencias.
CARPETA_EQUIVALENCIAS = RAIZ / "datos" / "equivalencias"
# Volatilidad de 2023 a 2026, ya calculada con los provisionales.
VOLATILIDAD_2026 = (
    RAIZ / "datos" / "procesados" / "provisional_2026" / "volatilidad_2023_2026.csv"
)
# Carpeta y fichero de salida.
SALIDA = RAIZ / "datos" / "procesados" / "serie_historica"
FICHERO_SALIDA = SALIDA / "volatilidad.csv"

# Pares de elecciones seguidas. Cada uno es una tupla con:
# (par, elección que se compara, fecha de la anterior AAAAMM,
#  fecha de la posterior AAAAMM, tabla de equivalencias).
# 2019A es abril de 2019 y 2019N, noviembre de 2019.
PARES = [
    ("1977-1979", "1979", "197706", "197903", "candidaturas_1977_1979.csv"),
    ("1979-1982", "1982", "197903", "198210", "candidaturas_1979_1982.csv"),
    ("1982-1986", "1986", "198210", "198606", "candidaturas_1982_1986.csv"),
    ("1986-1989", "1989", "198606", "198910", "candidaturas_1986_1989.csv"),
    ("1989-1993", "1993", "198910", "199306", "candidaturas_1989_1993.csv"),
    ("1993-1996", "1996", "199306", "199603", "candidaturas_1993_1996.csv"),
    ("1996-2000", "2000", "199603", "200003", "candidaturas_1996_2000.csv"),
    ("2000-2004", "2004", "200003", "200403", "candidaturas_2000_2004.csv"),
    ("2004-2008", "2008", "200403", "200803", "candidaturas_2004_2008.csv"),
    ("2008-2011", "2011", "200803", "201111", "candidaturas_2008_2011.csv"),
    ("2011-2015", "2015", "201111", "201512", "candidaturas_2011_2015.csv"),
    ("2015-2016", "2016", "201512", "201606", "candidaturas_2015_2016.csv"),
    ("2016-2019A", "2019A", "201606", "201904", "candidaturas_2016_2019abr.csv"),
    ("2019A-2019N", "2019N", "201904", "201911", "candidaturas_2019abr_2019nov.csv"),
    ("2019N-2023", "2023", "201911", "202307", "candidaturas_2019_2023.csv"),
]

# Nombre del grupo residual de la versión b_resto.
RESTO = "RESTO"


def ruta_zip(fecha):
    """Ruta del ZIP de Interior de una elección.

    fecha: "197903", "201911"...
    """
    # Por ejemplo, datos/originales/interior/congreso_197903/02197903_MESA.zip.
    return CARPETA_INTERIOR / ("congreso_" + fecha) / ("02" + fecha + "_MESA.zip")


def votos_nacionales(fecha):
    """Votos nacionales de cada candidatura (cabecera nacional) en una
    elección: tabla con cod_cand, siglas, votos y escanos."""
    # Ruta del ZIP de esa elección.
    ruta = ruta_zip(fecha)
    # Lee los votos por provincia y las candidaturas, y suma cada
    # candidatura a su cabecera nacional.
    return agregar_nacional(leer_votos_provincia(ruta), leer_candidaturas(ruta))


def cambios_resto(df_nacional, df_equivalencias, fecha):
    """Diccionario {cod_cand: "RESTO"} con las candidaturas de una
    elección que no están en la tabla de equivalencias.

    Sirve para la versión b_resto: en lugar de contar cada candidatura
    pequeña como nueva o desaparecida, se juntan todas en un solo grupo
    residual, como hace Emanuele con los partidos de menos del 0,1 %.
    """
    # Códigos de la tabla en esa elección, como conjunto (set) para
    # buscar rápido.
    en_tabla = set(df_equivalencias.loc[
        df_equivalencias["eleccion"] == fecha, "cod_cand"
    ])
    # Diccionario vacío que se va llenando.
    cambios = {}
    # Recorre todos los códigos de candidatura de la elección.
    for cod_cand in df_nacional["cod_cand"]:
        # Si no está en la tabla, va al grupo residual.
        if cod_cand not in en_tabla:
            cambios[cod_cand] = RESTO
    return cambios


def volatilidad_par(par, eleccion, fecha_antes, fecha_despues, fichero,
                    nacionales):
    """Volatilidad de un par de elecciones en las versiones a, b y
    b_resto, con sus tres componentes.

    nacionales: diccionario {fecha: tabla de votos_nacionales}, para no
    leer dos veces el mismo ZIP (cada elección sale en dos pares).

    Devuelve una lista de diccionarios, uno por versión.
    """
    # Lee la tabla de equivalencias del par.
    eq = leer_equivalencias(CARPETA_EQUIVALENCIAS / fichero)
    # Votos nacionales de las dos elecciones (ya leídos).
    antes = nacionales[fecha_antes]
    despues = nacionales[fecha_despues]

    # Lista de filas de salida.
    filas = []
    # Las tres versiones: (nombre en la salida, columna de la tabla,
    # si se usa el grupo residual).
    for nombre, version, con_resto in [
        ("a", "a", False), ("b", "b", False), ("b_resto", "b", True),
    ]:
        # Sin grupo residual, no hay cambios sobre la tabla (None).
        cambios_antes = None
        cambios_despues = None
        # Con grupo residual, las candidaturas fuera de la tabla van a
        # "RESTO" en las dos elecciones.
        if con_resto:
            cambios_antes = cambios_resto(antes, eq, fecha_antes)
            cambios_despues = cambios_resto(despues, eq, fecha_despues)
        # Votos de cada grupo en cada elección: {grupo: votos}.
        grupos_antes = votos_por_grupo(antes, eq, fecha_antes, version, cambios_antes)
        grupos_despues = votos_por_grupo(
            despues, eq, fecha_despues, version, cambios_despues
        )
        # Regeneración, alteración, otros y total.
        partes = descomponer_volatilidad(grupos_antes, grupos_despues)
        # Una fila con el par, la elección, la versión y los componentes.
        filas.append({
            "par": par,
            "eleccion": eleccion,
            "version": nombre,
            "regeneracion": partes["regeneracion"],
            "alteracion": partes["alteracion"],
            "otros": partes["otros"],
            "total": partes["total"],
        })
    return filas


def filas_2026():
    """Filas de 2023-2026 (versiones a y b), leídas del cálculo con los
    resultados provisionales. Si el fichero no existe, lista vacía."""
    # Si todavía no se ha calculado 2026, no hay filas.
    if not VOLATILIDAD_2026.exists():
        return []
    # Lee la tabla: una fila por versión (a y b).
    df = pd.read_csv(VOLATILIDAD_2026)
    # Lista de filas de salida.
    filas = []
    # .iterrows() recorre la tabla fila a fila; "_" es el número de
    # fila, que no se usa.
    for _, fila in df.iterrows():
        filas.append({
            "par": "2023-2026",
            "eleccion": "2026",
            "version": fila["version"],
            "regeneracion": fila["regeneracion"],
            "alteracion": fila["alteracion"],
            "otros": fila["otros"],
            "total": fila["total"],
        })
    return filas


def calcular_serie():
    """Tabla con la volatilidad de todos los pares (una fila por par y
    versión), de 1977-1979 a 2023-2026."""
    # Fechas de todas las elecciones que hacen falta, sin repetir.
    # sorted() las ordena: "197706", "197903"...
    fechas = sorted({p[2] for p in PARES} | {p[3] for p in PARES})
    # Lee cada elección una sola vez: {fecha: tabla nacional}.
    nacionales = {fecha: votos_nacionales(fecha) for fecha in fechas}

    # Lista de filas de todos los pares.
    filas = []
    # Recorre los pares en orden. El asterisco (*) pasa los cinco
    # elementos de la tupla como cinco argumentos.
    for par in PARES:
        filas.extend(volatilidad_par(*par, nacionales))
    # Añade 2023-2026 al final.
    filas.extend(filas_2026())
    # Convierte la lista de diccionarios en una tabla.
    return pd.DataFrame(filas)


def main():
    # Calcula la serie.
    serie = calcular_serie()
    # Crea la carpeta de salida si no existe (exist_ok: no da error si ya
    # existe; parents: crea también las carpetas intermedias).
    SALIDA.mkdir(parents=True, exist_ok=True)
    # Guarda la tabla sin la columna del índice de pandas.
    serie.to_csv(FICHERO_SALIDA, index=False)
    # Muestra en pantalla las versiones a y b, redondeadas a 2 decimales.
    print(serie[serie["version"] != "b_resto"].round(2).to_string(index=False))
    print("Escrito:", FICHERO_SALIDA)


# Solo se ejecuta main() si el fichero se lanza directamente, no si se
# importa desde otro módulo (por ejemplo, desde los tests).
if __name__ == "__main__":
    main()
