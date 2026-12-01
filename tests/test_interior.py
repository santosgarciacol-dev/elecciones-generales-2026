"""Tests de la lectura y las comprobaciones de los ficheros de Interior.

Comprueban las tablas de las elecciones al Congreso de julio de 2023
contra cifras conocidas: tamaños, estructura, coherencia interna y
resultado oficial publicado en el BOE (BOE-A-2023-18907).

El ZIP original no está en git (datos/originales/ se ignora). Si no
está en el equipo, los tests se saltan en lugar de fallar.
"""

from pathlib import Path

import pytest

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

# Raíz del proyecto: este fichero está en tests/, la raíz es su padre.
RAIZ = Path(__file__).resolve().parents[1]
ZIP_2023 = (
    RAIZ / "datos" / "originales" / "interior"
    / "congreso_202307" / "02202307_MESA.zip"
)

# Si el ZIP no existe, todos los tests de este fichero se saltan.
pytestmark = pytest.mark.skipif(
    not ZIP_2023.exists(),
    reason="Falta el ZIP de Interior de 2023 (ver docs/fuentes.md)",
)


# ---------------------------------------------------------------------
# Fixtures: las tablas se leen una sola vez y se comparten entre tests
# ---------------------------------------------------------------------

@pytest.fixture(scope="module")
def mesas():
    return leer_mesas(ZIP_2023)


@pytest.fixture(scope="module")
def votos():
    return leer_votos(ZIP_2023)


@pytest.fixture(scope="module")
def candidaturas():
    return leer_candidaturas(ZIP_2023)


@pytest.fixture(scope="module")
def totales_prov():
    return leer_totales_provincia(ZIP_2023)


@pytest.fixture(scope="module")
def votos_prov():
    return leer_votos_provincia(ZIP_2023)


# ---------------------------------------------------------------------
# Tamaño
# ---------------------------------------------------------------------

def test_numero_de_mesas(mesas):
    # 60.314 mesas + 52 filas del CERA (una por provincia).
    assert len(mesas) == 60366
    assert mesas["es_cera"].sum() == 52


def test_numero_de_filas_de_votos(votos):
    assert len(votos) == 647022


def test_numero_de_candidaturas(candidaturas):
    assert len(candidaturas) == 84


def test_52_provincias(mesas, votos, totales_prov):
    assert mesas["provincia"].nunique() == 52
    assert votos["provincia"].nunique() == 52
    assert len(totales_prov) == 52


# ---------------------------------------------------------------------
# Estructura
# ---------------------------------------------------------------------

def test_sin_provincia_99(mesas, votos):
    # Las filas de totales del CERA se eliminan al leer.
    assert (mesas["provincia"] != "99").all()
    assert (votos["provincia"] != "99").all()


def test_id_mesa_unico(mesas):
    assert mesas["id_mesa"].is_unique


def test_codigo_candidatura_unico(candidaturas):
    assert candidaturas["cod_cand"].is_unique


def test_seccion_ine(mesas):
    # 10 caracteres en todas las mesas reales y vacía en el CERA.
    reales = mesas[~mesas["es_cera"]]
    cera = mesas[mesas["es_cera"]]
    assert (reales["seccion_ine"].str.len() == 10).all()
    assert cera["seccion_ine"].isna().all()


def test_codigos_conservan_ceros(mesas):
    # Si los códigos se hubieran leído como números, "04" sería "4".
    assert (mesas["provincia"].str.len() == 2).all()
    assert (mesas["municipio"].str.len() == 3).all()
    assert (mesas["seccion"].str.len() == 4).all()


# ---------------------------------------------------------------------
# Coherencia
# ---------------------------------------------------------------------

def test_comprobacion_1_longitudes():
    assert comprobar_longitudes(ZIP_2023).empty


def test_comprobacion_2_mesas_votos(mesas, votos):
    assert comprobar_mesas_votos(mesas, votos).empty


def test_comprobacion_3a_solo_toledo(votos, votos_prov):
    # Discrepancia conocida (docs/decisiones.md, 01/12/2026): solo en
    # Toledo y en 7 candidaturas. Si cambia, hay que revisarla.
    diferencias = comprobar_votos_provincia(votos, votos_prov)
    assert set(diferencias["provincia"]) == {"45"}
    assert len(diferencias) == 7


def test_comprobacion_3b_solo_toledo_y_cantabria(mesas, totales_prov):
    # Discrepancia conocida: blancos y nulos en Cantabria (39) y Toledo
    # (45), y votos a candidaturas en Toledo. El censo coincide en todas.
    diferencias = comprobar_totales_provincia(mesas, totales_prov)
    parejas = set(zip(diferencias["provincia"], diferencias["columna"]))
    assert parejas == {
        ("39", "votos_blanco"),
        ("39", "votos_nulos"),
        ("45", "votos_blanco"),
        ("45", "votos_nulos"),
        ("45", "votos_candidaturas"),
    }


# ---------------------------------------------------------------------
# Resultado oficial (BOE-A-2023-18907)
# ---------------------------------------------------------------------

def test_350_escanos(totales_prov):
    assert totales_prov["escanos"].sum() == 350


def test_toledo_coincide_con_boe(votos_prov, candidaturas):
    # Votos oficiales de Toledo según el BOE.
    boe = {"PP": 146533, "PSOE": 126072, "VOX": 76044, "SUMAR": 31876}
    toledo = votos_prov[votos_prov["provincia"] == "45"].merge(
        candidaturas[["cod_cand", "siglas"]], on="cod_cand"
    )
    votos_por_siglas = dict(zip(toledo["siglas"], toledo["votos"]))
    for siglas, votos_boe in boe.items():
        assert votos_por_siglas[siglas] == votos_boe


def test_blancos_y_nulos_coinciden_con_boe(totales_prov):
    # Toledo (45) y Cantabria (39), según el BOE.
    boe = {
        "45": {"votos_blanco": 2611, "votos_nulos": 5788},
        "39": {"votos_blanco": 3262, "votos_nulos": 4995},
    }
    for provincia, valores in boe.items():
        fila = totales_prov[totales_prov["provincia"] == provincia].iloc[0]
        for columna, valor_boe in valores.items():
            assert fila[columna] == valor_boe
