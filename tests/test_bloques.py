"""Tests de la volatilidad entre bloques."""

import pandas as pd
import pytest

from estudio.indices.bloques import PROVISIONAL, bloque, volatilidad_bloques


def test_volatilidad_bloques_inventada():
    # Izquierda 50 → 45, derecha 45 → 52, otros 5 → 3: (5 + 7 + 2) / 2 = 7.
    a = pd.DataFrame({"izquierda": [50.0], "derecha": [45.0], "otros": [5.0]}, index=["x"])
    b = pd.DataFrame({"izquierda": [45.0], "derecha": [52.0], "otros": [3.0]}, index=["x"])
    assert volatilidad_bloques(a, b)["x"] == pytest.approx(7.0)


def test_asignacion():
    assert bloque("PSOE", "202307") == "izquierda"
    assert bloque("PP", "202307") == "derecha"
    assert bloque("EAJ-PNV", "202307") == "otros"
    assert bloque("Cs", "201911") == "derecha"
    assert bloque("Cs", "201911", cs_derecha=False) == "otros"


@pytest.mark.skipif(not PROVISIONAL.exists(), reason="Faltan los provisionales de 2026")
def test_porcentajes_suman_100():
    from estudio.indices.bloques import porcentajes, votos_2026
    p = porcentajes(votos_2026())
    assert (p.sum(axis=1).round(6) == 100).all()
