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
