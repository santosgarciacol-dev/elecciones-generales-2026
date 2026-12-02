"""Volatilidad de Pedersen entre dos elecciones, con la tabla de
equivalencias de candidaturas hecha a mano.

La tabla (datos/equivalencias/candidaturas_AAAA_AAAA.csv) asigna a
cada candidatura nacional un grupo en dos versiones (decisión del
02/12/2026):

- grupo_a, versión estricta: solo continúa el mismo partido o la
  misma coalición; las coaliciones nuevas son partidos nuevos.
- grupo_b, versión continuación: una candidatura continúa a todas las
  de la elección anterior cuyos partidos contiene (se suman).

Las candidaturas que no están en la tabla (menos del 0,1 % de los
votos en las dos elecciones) cuentan como nuevas o desaparecidas.
"""

import pandas as pd

from estudio.indices.basicos import pedersen


def leer_equivalencias(ruta_csv):
    """Lee la tabla de equivalencias. Todo como texto (dtype=str) para
    conservar los ceros de los códigos ("000094")."""
    return pd.read_csv(ruta_csv, dtype=str)


def votos_por_grupo(df_nacional, df_equivalencias, eleccion, version):
    """Suma los votos nacionales de cada grupo de una elección.

    df_nacional: tabla de agregar_nacional (cod_cand, siglas, votos...).
    df_equivalencias: tabla de leer_equivalencias.
    eleccion: "201911", "202307"...
    version: "a" o "b".

    Devuelve un diccionario {grupo: votos}.
    """
    columna = "grupo_" + version
    # Filas de la tabla de equivalencias de esta elección, como
    # diccionario {cod_cand: grupo}.
    eq = df_equivalencias[df_equivalencias["eleccion"] == eleccion]
    a_grupo = dict(zip(eq["cod_cand"], eq[columna]))

    grupos = {}
    for cod_cand, votos in zip(df_nacional["cod_cand"], df_nacional["votos"]):
        # Si la candidatura no está en la tabla, su grupo es único
        # ("202307-000014") y no coincide con nada de la otra
        # elección: cuenta como nueva o desaparecida.
        grupo = a_grupo.get(cod_cand, eleccion + "-" + cod_cand)
        # Suma los votos al grupo (empezando en 0 si es el primero).
        grupos[grupo] = grupos.get(grupo, 0) + votos
    return grupos


def volatilidad_nacional(nacional_antes, nacional_despues, df_equivalencias,
                         eleccion_antes, eleccion_despues):
    """Pedersen nacional entre dos elecciones, en las dos versiones.

    Devuelve un diccionario {"a": valor, "b": valor}.
    """
    resultado = {}
    for version in ["a", "b"]:
        antes = votos_por_grupo(
            nacional_antes, df_equivalencias, eleccion_antes, version
        )
        despues = votos_por_grupo(
            nacional_despues, df_equivalencias, eleccion_despues, version
        )
        resultado[version] = pedersen(antes, despues)
    return resultado
