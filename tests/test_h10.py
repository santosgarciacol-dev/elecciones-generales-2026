"""Tests de H10 (disponibilidad electoral de los jóvenes).

Casos hechos a mano para las reglas del pre-registro y comprobación del
lector del estudio 3584 contra su ficha técnica.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from estudio.leer.cis import leer_3584
from estudio.modelos.h10 import (
    BLOQUES_CON_REGIONALES, bootstrap, clasificar, diferencia, joven,
    mayor_de, veredicto,
)

RAIZ = Path(__file__).resolve().parents[1]
ZIP_3584 = RAIZ / "datos" / "originales" / "cis" / "3584" / "MD3584.zip"


def entrevista(notas, edad=25, peso=1.0, provincia="28", regionales=None):
    """Una fila con las notas de los seis partidos principales (lista de 6)
    y, si se dan, de los regionales {número: nota}; el resto, 96."""
    fila = {"provincia": provincia, "edad": edad, "peso": peso}
    for k in range(1, 27):
        fila[f"PROBPARTIDOS_{k}"] = 96
    for k, nota in enumerate(notas, start=1):
        fila[f"PROBPARTIDOS_{k}"] = nota
    for k, nota in (regionales or {}).items():
        fila[f"PROBPARTIDOS_{k}"] = nota
    return fila


def test_clasificar_reglas_basicas():
    df = pd.DataFrame([
        # PP 8 y Vox 7: disponible, mismo bloque (derecha), no cruza.
        entrevista([8, 0, 7, 0, 0, 0]),
        # PSOE 9 y PP 7: disponible y cruza.
        entrevista([7, 9, 0, 0, 0, 0]),
        # Solo PSOE 10: no disponible.
        entrevista([0, 10, 0, 0, 0, 0]),
        # Todo «no sabe»/«no contesta»: no válido (queda fuera).
        entrevista([98, 99, 98, 98, 99, 98]),
        # Todo «no conoce» (97): válido, no considera ninguno.
        entrevista([97, 97, 97, 97, 97, 97]),
    ])
    c = clasificar(df)
    assert list(c["disponible"]) == [True, True, False, False, False]
    assert list(c["cruza"]) == [False, True, False, False, False]
    assert list(c["valido"]) == [True, True, True, False, True]


def test_cortes_6_y_8():
    # PP 6 y PSOE 6: con corte 6 cruza; con 7 no está disponible.
    df = pd.DataFrame([entrevista([6, 6, 0, 0, 0, 0])])
    assert bool(clasificar(df, corte=6)["cruza"].iloc[0])
    assert not bool(clasificar(df, corte=7)["disponible"].iloc[0])


def test_regionales_cuentan_para_disponible_pero_no_para_cruzar():
    # PNV (26, «ninguno») 8 y PSOE 8: disponible con regionales, no cruza.
    df = pd.DataFrame([entrevista([0, 8, 0, 0, 0, 0], regionales={26: 8})])
    c = clasificar(df, bloques=BLOQUES_CON_REGIONALES)
    assert bool(c["disponible"].iloc[0])
    assert not bool(c["cruza"].iloc[0])


def test_diferencia_ponderada_a_mano():
    df = pd.DataFrame([
        # Jóvenes disponibles: uno cruza (peso 3), otro no (peso 1): 75 %.
        entrevista([7, 9, 0, 0, 0, 0], edad=20, peso=3.0),
        entrevista([8, 0, 7, 0, 0, 0], edad=22, peso=1.0),
        # Mayores disponibles: uno cruza (peso 1), otro no (peso 1): 50 %.
        entrevista([7, 9, 0, 0, 0, 0], edad=60, peso=1.0),
        entrevista([8, 0, 7, 0, 0, 0], edad=70, peso=1.0),
        # 30 a 44 años: no entra en la comparación principal.
        entrevista([7, 9, 0, 0, 0, 0], edad=35, peso=5.0),
    ])
    c = clasificar(df)
    assert diferencia(c, joven, mayor_de(45)) == pytest.approx(0.25)


def test_bootstrap_reproducible_con_la_semilla():
    df = pd.DataFrame(
        [entrevista([7, 9, 0, 0, 0, 0], edad=20, provincia="01"),
         entrevista([8, 0, 7, 0, 0, 0], edad=25, provincia="01"),
         entrevista([7, 9, 0, 0, 0, 0], edad=60, provincia="02"),
         entrevista([8, 0, 7, 0, 0, 0], edad=65, provincia="02")] * 5
    )
    c = clasificar(df)
    a = bootstrap(c, joven, mayor_de(45), replicas=20)
    b = bootstrap(c, joven, mayor_de(45), replicas=20)
    assert np.array_equal(a, b)


def test_veredicto():
    assert veredicto(0.08, 0.02, 0.14) == "apoyada"
    assert veredicto(0.01, -0.02, 0.04) == "refutada"
    # Intervalo por encima de 0 pero estimación por debajo de 5 puntos.
    assert veredicto(0.04, 0.01, 0.07) == "no concluyente"
    assert veredicto(0.06, -0.01, 0.13) == "no concluyente"


@pytest.mark.skipif(not ZIP_3584.exists(), reason="Falta el ZIP del CIS 3584")
def test_lector_3584():
    cis = leer_3584(ZIP_3584)
    # Ficha técnica: 45.074 entrevistas realizadas.
    assert len(cis) == 45074
    assert cis["peso"].mean() == pytest.approx(1, abs=0.001)
    assert cis["edad"].min() >= 18
    # Las notas de P6 solo toman los códigos documentados.
    validos = set(range(0, 11)) | {96, 97, 98, 99}
    for k in range(1, 27):
        assert set(cis[f"PROBPARTIDOS_{k}"].unique()) <= validos
