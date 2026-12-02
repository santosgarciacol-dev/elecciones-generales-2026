"""Tests del análisis exploratorio de la participación por municipio.

Comprueban que las sumas municipales cuadran con los totales ya
validados: 2023 (mesas sin CERA) y 2026 (provisionales nacionales).
"""

import pandas as pd
import pytest

from estudio.exploratorio.participacion_municipal import (
    JSON_2026, ZIP_2023, municipios_2023, municipios_2026,
)
from estudio.leer.provisionales import leer_json, resumen_ambito

pytestmark = pytest.mark.skipif(
    not (ZIP_2023.exists() and (JSON_2026 / "nacional_1.json").exists()),
    reason="Faltan los datos de 2023 o los provisionales de 2026",
)


def test_2023_suma_el_cer():
    # 2023 sin CERA: 70,40 % sobre el CER (test_serie_participacion).
    m = municipios_2023()
    assert abs(100 * m["votantes"].sum() / m["censo"].sum() - 70.40) < 0.02


def test_2026_suma_el_total_provisional():
    m = municipios_2026()
    nacional = resumen_ambito(leer_json(JSON_2026 / "nacional_1.json"))
    assert m["votantes"].sum() == nacional["votantes"]
