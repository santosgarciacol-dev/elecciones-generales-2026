"""Reparto de escaños por la ley D'Hondt.

Sigue el artículo 163 de la LOREG (Ley Orgánica 5/1985).

En Ceuta y Melilla (1 escaño) la ley elige a la candidatura más
votada (art. 163.2). Con un solo escaño, D'Hondt da el mismo
resultado, así que la misma función sirve para las 52 provincias.
"""

import pandas as pd

# Barrera: 3 por 100 de los votos válidos (art. 163.1.a).
# Se guarda como dos enteros (3 de cada 100) y no como 0.03,
# para comparar sin decimales y evitar errores de redondeo.
BARRERA_NUMERADOR = 3
BARRERA_DENOMINADOR = 100


def repartir_dhondt(votos, escanos, votos_blanco):
    """Reparte los escaños de una circunscripción.

    votos: diccionario {código de candidatura: votos}.
    escanos: escaños de la circunscripción.
    votos_blanco: votos en blanco (cuentan para la barrera).

    Devuelve un diccionario {código de candidatura: escaños}
    con todas las candidaturas, también las que sacan 0.
    """
    # Votos válidos = votos a candidaturas + en blanco (art. 96.5).
    votos_validos = sum(votos.values()) + votos_blanco

    # Barrera: solo entran las que tienen al menos el 3 %.
    en_reparto = {}
    for candidatura, n_votos in votos.items():
        if n_votos * BARRERA_DENOMINADOR >= BARRERA_NUMERADOR * votos_validos:
            en_reparto[candidatura] = n_votos

    # Tabla de cocientes (art. 163.1.c): votos / 1, 2, ..., escanos.
    # Cada tupla: (cociente, votos totales, candidatura).
    cocientes = []
    for candidatura, n_votos in en_reparto.items():
        for divisor in range(1, escanos + 1):
            cocientes.append((n_votos / divisor, n_votos, candidatura))

    # De mayor a menor por cociente y, si empatan, por votos
    # totales (regla de empate del art. 163.1.d).
    cocientes = sorted(cocientes, reverse=True)

    # Empate total (mismo cociente y mismos votos) entre el
    # último que entra y el primero que se queda fuera: la ley
    # manda sorteo (art. 163.1.d) y el programa no puede hacerlo.
    if len(cocientes) > escanos:
        ultimo_dentro = cocientes[escanos - 1]
        primero_fuera = cocientes[escanos]
        if (ultimo_dentro[0] == primero_fuera[0]
                and ultimo_dentro[1] == primero_fuera[1]):
            raise ValueError(
                f"Empate total por el último escaño entre "
                f"{ultimo_dentro[2]} y {primero_fuera[2]}: "
                f"la ley manda sorteo (art. 163.1.d)."
            )

    # Los escaños van a los cocientes más altos.
    ganadores = cocientes[:escanos]

    # Contar escaños por candidatura, empezando todas en 0.
    resultado = {}
    for candidatura in votos:
        resultado[candidatura] = 0
    for _, _, candidatura in ganadores:
        resultado[candidatura] += 1

    return resultado


def repartir_provincias(df_votos_prov, df_totales_prov):
    """Aplica repartir_dhondt a cada provincia.

    df_votos_prov: tabla de leer_votos_provincia (fichero 08).
    df_totales_prov: tabla de leer_totales_provincia (fichero 07).

    Devuelve una tabla con una fila por provincia y candidatura
    y las columnas provincia, cod_cand y escanos.
    """
    filas = []
    for _, fila in df_totales_prov.iterrows():
        cod_prov = fila["provincia"]

        # Votos de las candidaturas de esta provincia, como
        # diccionario {cod_cand: votos}.
        df_prov = df_votos_prov[df_votos_prov["provincia"] == cod_prov]
        votos = dict(zip(df_prov["cod_cand"], df_prov["votos"]))

        escanos = repartir_dhondt(
            votos, fila["escanos"], fila["votos_blanco"]
        )

        for cod_cand, n_escanos in escanos.items():
            filas.append({
                "provincia": cod_prov,
                "cod_cand": cod_cand,
                "escanos": n_escanos,
            })

    return pd.DataFrame(filas, columns=["provincia", "cod_cand", "escanos"])
