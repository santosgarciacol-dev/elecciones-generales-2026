"""Tests de las elecciones al Congreso de noviembre de 2019.

Se leen con el mismo lector que 2023 (estudio.leer.interior) y pasan
las mismas comprobaciones. La prueba externa principal es la serie
de índices de Gallagher (ElectionIndices.pdf, página 41: LSq 6,36,
Eff Nv 6,07, Eff Ns 4,68; ver docs/fuentes.md).

Se saltan si no está el ZIP de Interior de 2019.
"""

from pathlib import Path

import pytest

from estudio.escanos.dhondt import repartir_provincias
from estudio.indices.por_territorio import agregar_nacional, indices_nacionales
from estudio.leer.interior import (
    leer_candidaturas,
    leer_mesas,
    leer_totales_provincia,
    leer_votos,
    leer_votos_provincia,
)
from estudio.validar.interior import (
    comprobar_longitudes,
    comprobar_mesas_votos,
    comprobar_totales_provincia,
    comprobar_votos_provincia,
)

RAIZ = Path(__file__).resolve().parents[1]
ZIP_2019 = (
    RAIZ / "datos" / "originales" / "interior"
    / "congreso_201911" / "02201911_MESA.zip"
)

pytestmark = pytest.mark.skipif(
    not ZIP_2019.exists(),
    reason="Falta el ZIP de Interior de noviembre de 2019 (ver docs/fuentes.md)",
)


@pytest.fixture(scope="module")
def mesas():
    return leer_mesas(ZIP_2019)


@pytest.fixture(scope="module")
def votos():
    return leer_votos(ZIP_2019)


@pytest.fixture(scope="module")
def totales_prov():
    return leer_totales_provincia(ZIP_2019)


@pytest.fixture(scope="module")
def votos_prov():
    return leer_votos_provincia(ZIP_2019)


# ---------------------------------------------------------------------
# Tamaño y coherencia
# ---------------------------------------------------------------------

def test_tamanos(mesas, votos, totales_prov):
    # 59.555 mesas + 52 filas del CERA.
    assert len(mesas) == 59607
    assert mesas["es_cera"].sum() == 52
    assert len(votos) == 770266
    assert len(totales_prov) == 52
    assert totales_prov["escanos"].sum() == 350


def test_comprobacion_1_longitudes():
    assert comprobar_longitudes(ZIP_2019).empty


def test_comprobacion_2_mesas_votos(mesas, votos):
    assert comprobar_mesas_votos(mesas, votos).empty


def test_comprobacion_3a_votos_cuadran(votos, votos_prov):
    # En 2019 los votos de las mesas coinciden con el total provincial
    # en todas las provincias y candidaturas.
    assert comprobar_votos_provincia(votos, votos_prov).empty


def test_comprobacion_3b_solo_difiere_el_censo(mesas, totales_prov):
    # Discrepancia conocida (docs/decisiones.md, 02/12/2026): solo el
    # censo de escrutinio difiere, en 46 provincias. Blancos, nulos y
    # votos a candidaturas cuadran en todas.
    diferencias = comprobar_totales_provincia(mesas, totales_prov)
    assert set(diferencias["columna"]) == {"censo_escrutinio"}
    assert len(diferencias) == 46


# ---------------------------------------------------------------------
# Escaños e índices
# ---------------------------------------------------------------------

def test_dhondt_coincide_con_el_oficial(votos_prov, totales_prov):
    comparacion = repartir_provincias(votos_prov, totales_prov).merge(
        votos_prov[["provincia", "cod_cand", "candidatos"]],
        on=["provincia", "cod_cand"],
    )
    assert len(comparacion) == len(votos_prov)
    assert (comparacion["escanos"] == comparacion["candidatos"]).all()


def test_indices_coinciden_con_gallagher(votos_prov):
    # Gallagher publica dos decimales: se admite media centésima.
    nacional = agregar_nacional(votos_prov, leer_candidaturas(ZIP_2019))
    indices = indices_nacionales(nacional)
    assert indices["gallagher"] == pytest.approx(6.36, abs=0.005)
    assert indices["nep_votos"] == pytest.approx(6.07, abs=0.005)
    assert indices["nep_escanos"] == pytest.approx(4.68, abs=0.005)
