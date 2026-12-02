"""Tests de la regla de H9 con datos inventados."""

import pandas as pd

from estudio.modelos.h9 import puesto, veredicto


def test_puesto():
    s = pd.Series([10.0, 5.0, 7.0, 9.1])
    assert puesto(s, 10.0) == 1
    assert puesto(s, 9.1) == 2
    assert puesto(s, 5.0) == 4


def test_regla_del_preregistro():
    # Salto 1.º y volatilidad fuera de las tres mayores en A y en B.
    assert veredicto(1, 11, 10) == "apoyada"
    # Salto 3.º: refutada.
    assert veredicto(3, 11, 10) == "refutada"
    # Volatilidad entre las tres mayores en las dos versiones: refutada.
    assert veredicto(1, 2, 3) == "refutada"
    # Las versiones no coinciden: no concluyente.
    assert veredicto(1, 2, 5) == "no concluyente"
