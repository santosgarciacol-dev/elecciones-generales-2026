"""Tests del PSI y de la innovación con datos inventados."""

import pandas as pd
import pytest

from estudio.indices.institucionalizacion import innovacion, psi


def test_psi_umbral_85():
    # Chiaramonte y Emanuele (2019, nota 12): tres elecciones con
    # volatilidad 20 y regeneración 10 dan PSI = 85, sea cual sea el peso.
    serie = pd.DataFrame({"total": [20.0] * 3, "regeneracion": [10.0] * 3},
                         index=["2016", "2019A", "2019N"])
    assert psi(serie, "2019N", ["2016", "2019A", "2019N"]) == pytest.approx(85.0)


def test_innovacion():
    # A pasa de 0,5 % a 3 % (cruza el 1 %); B ya estaba por encima.
    antes = {"A": 5, "B": 995}
    despues = {"A": 30, "B": 970}
    assert innovacion(antes, despues) == pytest.approx(3.0)
