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


# ---------------------------------------------------------------------
# Resultado oficial (BOE-A-2019-17344, con la corrección BOE-A-2019-18147)
# ---------------------------------------------------------------------

def test_totales_coinciden_con_boe(totales_prov):
    # Cuadro I, total estatal (CERA incluido).
    assert totales_prov["censo_escrutinio"].sum() == 37001379
    votantes = (
        totales_prov["votos_blanco"] + totales_prov["votos_nulos"]
        + totales_prov["votos_candidaturas"]
    )
    assert votantes.sum() == 24507715
    assert totales_prov["votos_candidaturas"].sum() == 24041001
    assert totales_prov["votos_blanco"].sum() == 217227
    assert totales_prov["votos_nulos"].sum() == 249487


def test_provincias_coinciden_con_boe(totales_prov):
    # Cuadro I: electores, votos a candidaturas, blancos y nulos de las
    # tres provincias con más diferencia de censo entre mesas y total
    # (Navarra, Badajoz) y de Toledo.
    boe = {
        "45": (525752, 360813, 2661, 5145),
        "31": (512826, 331531, 3451, 3014),
        "06": (554994, 366560, 3599, 6781),
    }
    columnas = ["censo_escrutinio", "votos_candidaturas", "votos_blanco", "votos_nulos"]
    for provincia, valores in boe.items():
        fila = totales_prov[totales_prov["provincia"] == provincia].iloc[0]
        assert tuple(fila[columnas]) == valores


def test_nacional_coincide_con_boe(votos_prov):
    # Cuadro II, total estatal. El BOE da aparte el PSC (794.666 votos,
    # 12 escaños) y PP-FORO (129.945, 2); con la cabecera nacional se
    # suman al PSOE (5.997.533, 108) y al PP (4.917.095, 87).
    # MÁS PAÍS-EQUO: 330.345 votos según la corrección de errores
    # (en la primera publicación, 353.541).
    nacional = agregar_nacional(votos_prov, leer_candidaturas(ZIP_2019))
    boe = {
        "PSOE": (5997533 + 794666, 108 + 12),
        "PP": (4917095 + 129945, 87 + 2),
        "VOX": (3656979, 52),
        "PODEMOS-IU": (2381960, 26),
        "Cs": (1650318, 10),
        "ERC-SOBIRANISTES": (874859, 13),
        "ECP-GUANYEM": (549173, 7),
        "JxCAT-JUNTS": (530225, 8),
        "EAJ-PNV": (379002, 6),
        "EH Bildu": (277621, 5),
        "CUP-PR": (246971, 2),
        "PODEMOS-EU": (188231, 2),
        "CCa-PNC-NC": (124289, 2),
        "NA+": (99078, 2),
        "BNG": (120456, 1),
        "PRC": (68830, 1),
    }
    por_siglas = nacional.set_index("siglas")
    for siglas, (votos, escanos) in boe.items():
        assert por_siglas.loc[siglas, "votos"] == votos
        assert por_siglas.loc[siglas, "escanos"] == escanos
