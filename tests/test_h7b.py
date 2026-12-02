"""Tests de la simulación de H7b con datos inventados y pequeños.

Comprueban la mecánica: agrupar las candidaturas de Sumar 2023 en una
sola y las tres variantes del perímetro de UPC (desviaciones.md,
02/12/2026). No usan los datos de 2026.
"""

import pandas as pd

from estudio.modelos.h7b import simular, veredicto, veredicto_robusto


def _provincia(codigo, votos, escanos, blanco=0):
    # votos: {agrupacion: votos}. Los escaños de cada fila no se usan
    # salvo su suma, que es el total de la provincia.
    filas = [{"provincia": codigo, "agrupacion": a, "votos": v,
              "escanos": 0, "votos_blanco": blanco} for a, v in votos.items()]
    filas[0]["escanos"] = escanos
    return filas


def test_agrupar_gana_un_escano():
    # 3 escaños. Separadas: PP (7) 450 gana 2, PSOE (1) 300 gana 1;
    # FA (13) 140 y Podemos (12) 130 no llegan. Juntas, 270, ganan 1 al PP.
    d = pd.DataFrame(_provincia("99", {"7": 450, "1": 300, "13": 140, "12": 130}, 3))
    p = simular(d)
    assert int(p["izquierda_separadas"].iloc[0]) == 1
    assert int(p["izquierda_agrupadas"].iloc[0]) == 2
    assert veredicto(int(p["diferencia_izquierda"].sum())) == "apoyada"


def test_variantes_upc():
    # En Las Palmas (35), UPC (30) con 100 votos; NC tuvo 42.430 en 2023,
    # así que en "menos_nc" toda UPC se queda como NC y no se agrupa.
    d = pd.DataFrame(_provincia("35", {"7": 400, "1": 300, "13": 150, "30": 100}, 3))
    entera = simular(d, "entera")
    sin_upc = simular(d, "sin_upc")
    menos_nc = simular(d, "menos_nc")
    # Entera: FA + UPC = 250 → mismo resultado que con 250 votos juntos.
    assert int(entera["sumar2023_agrupadas"].iloc[0]) >= int(sin_upc["sumar2023_agrupadas"].iloc[0])
    # Menos NC: la parte agrupada es solo FA (150), igual que sin UPC.
    assert int(menos_nc["sumar2023_agrupadas"].iloc[0]) == int(sin_upc["sumar2023_agrupadas"].iloc[0])


def test_veredicto_robusto():
    assert veredicto_robusto(["refutada"] * 3) == "refutada"
    assert veredicto_robusto(["apoyada", "refutada", "refutada"]) == "no concluyente"
