"""Tests de H1, fuente encuesta, con datos inventados.

Comprueban la cuenta de la medida del pre-registro: ganancia neta de Vox
desde la no votación dividida por el cambio neto de Vox.
"""

import pandas as pd
import pytest

from estudio.modelos.h1_cis import preparar, proporcion


def _df(filas):
    # filas: lista de (recuerdo 2023, intención 2026, peso).
    return pd.DataFrame([{"provincia": "28", "recuerdo": r, "intencion": i, "peso": p}
                         for r, i, p in filas])


def test_cuenta_basica():
    # 10 entrevistas de peso 1:
    #  2 no votaron en 2023 y votarían a Vox (entradas);
    #  1 votó a Vox en 2023 y no votaría (salida);
    #  2 votaron a Vox y lo repiten; 2 PP → Vox; 3 PP → PP.
    # Vox 2023 = 3/10; Vox 2026 = 6/10; cambio = 0,3.
    # Ganancia neta desde la no votación = 0,2 - 0,1 = 0,1 → 1/3.
    filas = ([(9997, 3, 1)] * 2 + [(3, 9997, 1)] + [(3, 3, 1)] * 2
             + [(2, 3, 1)] * 2 + [(2, 2, 1)] * 3)
    r = proporcion(preparar(_df(filas)))
    assert r["cambio_neto_vox"] == pytest.approx(0.3)
    assert r["ganancia_neta_no_voto"] == pytest.approx(0.1)
    assert r["proporcion"] == pytest.approx(1 / 3)


def test_quedan_fuera_no_sabe_y_no_recuerda():
    # «No recuerda» (9998) en 2023 y «no sabe todavía» (9998) en 2026 salen.
    filas = [(9998, 3, 1), (2, 9998, 1), (2, 2, 1)]
    assert len(preparar(_df(filas))) == 1
