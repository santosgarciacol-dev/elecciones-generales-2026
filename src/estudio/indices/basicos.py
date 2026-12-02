"""Índices electorales básicos: participación, número efectivo
de partidos (Laakso y Taagepera) e índice de Gallagher.

Las funciones no protegen contra divisiones entre 0: un censo de 0
o una lista vacía son errores en los datos y deben verse como error,
no convertirse en un resultado.
"""

import math


def participacion(votantes, censo):
    """Votantes sobre censo, en porcentaje."""
    return votantes / censo * 100


def numero_efectivo(votos):
    """Número efectivo de partidos (Laakso y Taagepera, 1979).

    votos: lista con los votos (o los escaños) de cada partido.
    Devuelve 1 / suma de los cuadrados de las proporciones.
    """
    total = sum(votos)
    suma_cuadrados = 0
    for v in votos:
        suma_cuadrados += (v / total) ** 2
    return 1 / suma_cuadrados


def gallagher(votos, escanos):
    """Índice de desproporcionalidad de Gallagher (1991).

    votos, escanos: listas del mismo largo y en el mismo orden
    (la posición i de las dos es el mismo partido).
    Devuelve la raíz de la mitad de la suma de los cuadrados de
    las diferencias entre % de votos y % de escaños.
    """
    total_votos = sum(votos)
    total_escanos = sum(escanos)
    suma_cuadrados = 0
    for v, e in zip(votos, escanos):
        diferencia = v / total_votos * 100 - e / total_escanos * 100
        suma_cuadrados += diferencia ** 2
    return math.sqrt(suma_cuadrados / 2)


def pedersen(votos_antes, votos_despues):
    """Índice de volatilidad de Pedersen (1979).

    votos_antes, votos_despues: diccionarios {partido: votos} de dos
    elecciones. Un partido que solo está en uno de los dos cuenta con
    0 % en el otro (partido nuevo o desaparecido).

    Devuelve la mitad de la suma de los valores absolutos de los
    cambios de porcentaje. Va de 0 (nada cambia) a 100 (ningún partido
    repite).
    """
    total_antes = sum(votos_antes.values())
    total_despues = sum(votos_despues.values())

    # Todos los partidos de las dos elecciones, sin repetir.
    # set(...) es un conjunto: una colección sin elementos repetidos.
    # "|" une dos conjuntos.
    partidos = set(votos_antes) | set(votos_despues)

    suma_cambios = 0
    for partido in partidos:
        # .get(partido, 0) da los votos del partido, o 0 si no está.
        pct_antes = votos_antes.get(partido, 0) / total_antes * 100
        pct_despues = votos_despues.get(partido, 0) / total_despues * 100
        # abs(...) quita el signo: abs(-3) da 3.
        suma_cambios += abs(pct_despues - pct_antes)
    return suma_cambios / 2
