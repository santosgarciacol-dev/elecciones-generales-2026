"""Volatilidad de Pedersen entre dos elecciones, con la tabla de
equivalencias de candidaturas hecha a mano.

La tabla (datos/equivalencias/candidaturas_AAAA_AAAA.csv) asigna a
cada candidatura nacional un grupo en dos versiones (decisión del
02/12/2026):

- grupo_a, versión estricta: solo continúa el mismo partido o la
  misma coalición; las coaliciones nuevas son partidos nuevos.
- grupo_b, versión continuación: las fusiones y las escisiones se
  tratan como continuación. Una candidatura continúa a todas las de la
  elección anterior cuyos partidos contiene (fusión: se suman las de
  antes), y las candidaturas que salen de una anterior la continúan
  juntas (escisión: se suman las de después).

Las candidaturas que no están en la tabla (menos del 0,1 % de los
votos en las dos elecciones) cuentan como nuevas o desaparecidas.
"""

import pandas as pd

from estudio.indices.basicos import pedersen


def leer_equivalencias(ruta_csv):
    """Lee la tabla de equivalencias. Todo como texto (dtype=str) para
    conservar los ceros de los códigos ("000094")."""
    return pd.read_csv(ruta_csv, dtype=str)


def votos_por_grupo(df_nacional, df_equivalencias, eleccion, version,
                    cambios=None):
    """Suma los votos nacionales de cada grupo de una elección.

    df_nacional: tabla de agregar_nacional (cod_cand, siglas, votos...).
    df_equivalencias: tabla de leer_equivalencias.
    eleccion: "201911", "202307"...
    version: "a" o "b".
    cambios: opcional, diccionario {cod_cand: grupo} que sustituye la
        asignación de la tabla para esas candidaturas. Sirve para
        calcular variantes (por ejemplo, el criterio de otra fuente)
        sin tocar la tabla.

    Devuelve un diccionario {grupo: votos}.
    """
    columna = "grupo_" + version
    # Filas de la tabla de equivalencias de esta elección, como
    # diccionario {cod_cand: grupo}.
    eq = df_equivalencias[df_equivalencias["eleccion"] == eleccion]
    a_grupo = dict(zip(eq["cod_cand"], eq[columna]))
    # .update(otro) sobrescribe las claves que estén en "otro".
    if cambios:
        a_grupo.update(cambios)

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


# Umbral de Emanuele para separar los componentes: 1 % del voto
# nacional (libro de códigos del 21/09/2026, ver docs/fuentes.md).
UMBRAL_SISTEMA = 1


def descomponer_volatilidad(votos_antes, votos_despues):
    """Divide la volatilidad de Pedersen en los tres componentes de
    Emanuele (Chiaramonte y Emanuele, 2017).

    votos_antes, votos_despues: diccionarios {grupo: votos}, como los
    que devuelve votos_por_grupo.

    Cada grupo aporta la mitad de su cambio de porcentaje a uno de
    los tres componentes, según cómo cruza el umbral del 1 %:

    - regeneracion: está por encima del 1 % en una elección y por
      debajo en la otra (entra o sale del sistema).
    - alteracion: está por encima del 1 % en las dos.
    - otros: está por debajo del 1 % en las dos.

    Devuelve un diccionario con los tres componentes y el total
    (la suma de los tres, igual a pedersen(votos_antes, votos_despues)).
    """
    total_antes = sum(votos_antes.values())
    total_despues = sum(votos_despues.values())

    componentes = {"regeneracion": 0, "alteracion": 0, "otros": 0}
    # set(a) | set(b): todos los grupos de las dos elecciones, sin repetir.
    for grupo in set(votos_antes) | set(votos_despues):
        # .get(grupo, 0): los votos del grupo, o 0 si no se presentó.
        pct_antes = votos_antes.get(grupo, 0) / total_antes * 100
        pct_despues = votos_despues.get(grupo, 0) / total_despues * 100
        # La mitad del cambio, sin signo (abs), como en pedersen.
        aporte = abs(pct_despues - pct_antes) / 2

        # True/False: ¿está por encima del umbral en cada elección?
        dentro_antes = pct_antes >= UMBRAL_SISTEMA
        dentro_despues = pct_despues >= UMBRAL_SISTEMA
        if dentro_antes and dentro_despues:
            componentes["alteracion"] += aporte
        elif not dentro_antes and not dentro_despues:
            componentes["otros"] += aporte
        else:
            # Uno sí y otro no: entra o sale del sistema.
            componentes["regeneracion"] += aporte

    componentes["total"] = sum(componentes.values())
    return componentes
