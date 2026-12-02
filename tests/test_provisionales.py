"""Tests del lector de resultados provisionales de 2026.

Comprueban la coherencia interna de los JSON de la web de Interior y que
nuestro D'Hondt reproduce los escaños provisionales. Los datos no están
en git (datos/originales/): si faltan, los tests se saltan.
"""

from pathlib import Path

import pytest

from estudio.indices.provisional_2026 import CARPETA_JSON, provincias_2026
from estudio.leer.provisionales import (
    candidaturas, leer_json, resumen_ambito, votos_por_agrupacion,
)

CANDIDATURAS = CARPETA_JSON / "candidaturas_getPartidosColorAgrup.json"
NACIONAL = CARPETA_JSON / "nacional_1.json"

pytestmark = pytest.mark.skipif(
    not (CANDIDATURAS.exists() and NACIONAL.exists()),
    reason="Faltan los provisionales de 2026 (ver datos/originales/interior/congreso_202611_provisional/LEEME.md)",
)


@pytest.fixture(scope="module")
def tabla_candidaturas():
    return candidaturas(CANDIDATURAS)


@pytest.fixture(scope="module")
def provincias(tabla_candidaturas):
    return provincias_2026(tabla_candidaturas)


def test_agrupaciones_suman_votos_a_candidaturas(tabla_candidaturas):
    # En cada provincia, la suma por agrupación = votos a candidaturas.
    for ruta in sorted(Path(CARPETA_JSON).glob("provincia_[0-9][0-9].json")):
        datos = leer_json(ruta)
        assert votos_por_agrupacion(datos, tabla_candidaturas)["votos"].sum() == \
            resumen_ambito(datos)["votos_candidaturas"], ruta.name


def test_52_provincias_y_350_escanos(provincias):
    resumen, _ = provincias
    assert len(resumen) == 52
    assert resumen["escanos"].sum() == 350


def test_provincias_suman_el_total_nacional(provincias):
    resumen, largas = provincias
    nacional = resumen_ambito(leer_json(NACIONAL))
    assert resumen["votantes"].sum() == nacional["votantes"]
    assert largas["votos"].sum() == nacional["votos_candidaturas"]


def test_dhondt_reproduce_escanos_provisionales(provincias):
    resumen, _ = provincias
    assert resumen["dhondt_reproduce_escanos"].all()
