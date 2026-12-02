"""Tests de los índices electorales.

Dos grupos:
- Fórmulas con casos de resultado conocido. No necesitan datos.
- Julio de 2023, contra el BOE (BOE-A-2023-18907, cuadros I y II) y
  contra la participación sin CERA publicada (70,40 %). Se saltan si
  no está el ZIP de Interior (ver docs/fuentes.md).

Gallagher no publicó índices de 2023 (su serie acaba en noviembre de
2019, ver docs/fuentes.md). El número efectivo y el índice de
Gallagher de 2023 se comprueban con casos conocidos y con Toledo
calculado a mano. La comparación externa se hará con noviembre de
2019 (sesión 5b).
"""

from pathlib import Path

import pytest

from estudio.indices.basicos import gallagher, numero_efectivo, participacion
from estudio.indices.por_territorio import (
    agregar_nacional,
    indices_nacionales,
    indices_provincias,
    participacion_provincias,
)
from estudio.leer.interior import (
    leer_candidaturas,
    leer_mesas,
    leer_totales_provincia,
    leer_votos_provincia,
)

RAIZ = Path(__file__).resolve().parents[1]
ZIP_2023 = (
    RAIZ / "datos" / "originales" / "interior"
    / "congreso_202307" / "02202307_MESA.zip"
)

necesita_zip = pytest.mark.skipif(
    not ZIP_2023.exists(),
    reason="Falta el ZIP de Interior de 2023 (ver docs/fuentes.md)",
)


# ---------------------------------------------------------------------
# Fórmulas con resultado conocido
# ---------------------------------------------------------------------
# pytest.approx(x) acepta una diferencia minúscula de redondeo: los
# números con decimales no siempre salen exactos en el ordenador.

def test_participacion():
    assert participacion(1, 4) == pytest.approx(25)


def test_numero_efectivo_un_partido():
    assert numero_efectivo([100]) == pytest.approx(1)


def test_numero_efectivo_dos_iguales():
    assert numero_efectivo([50, 50]) == pytest.approx(2)


def test_numero_efectivo_ignora_partidos_con_cero():
    assert numero_efectivo([50, 50, 0]) == pytest.approx(2)


def test_gallagher_proporcional_da_cero():
    assert gallagher([60, 40], [3, 2]) == pytest.approx(0)


def test_gallagher_caso_a_mano():
    # 75 % y 25 % de votos, 100 % y 0 % de escaños.
    # Diferencias: -25 y 25. Raíz de (625 + 625) / 2 = 25.
    assert gallagher([75, 25], [1, 0]) == pytest.approx(25)


# ---------------------------------------------------------------------
# Julio de 2023
# ---------------------------------------------------------------------

@pytest.fixture(scope="module")
def votos_prov():
    return leer_votos_provincia(ZIP_2023)


@pytest.fixture(scope="module")
def participacion_2023():
    return participacion_provincias(
        leer_totales_provincia(ZIP_2023), leer_mesas(ZIP_2023)
    )


@pytest.fixture(scope="module")
def nacional(votos_prov):
    return agregar_nacional(votos_prov, leer_candidaturas(ZIP_2023))


@necesita_zip
def test_participacion_52_provincias_sin_huecos(participacion_2023):
    assert len(participacion_2023) == 52
    assert participacion_2023.notna().all().all()


@necesita_zip
def test_participacion_con_cera_coincide_con_boe(participacion_2023):
    # BOE-A-2023-18907, cuadro I, total estatal (CERA incluido).
    assert participacion_2023["censo_escrutinio_total"].sum() == 37469458
    assert participacion_2023["votantes_total"].sum() == 24952447


@necesita_zip
def test_participacion_sin_cera(participacion_2023):
    # Publicada: 70,40 % (escrutinio provisional de la noche electoral,
    # sin CERA). Con los totales definitivos sale 70,41 %: se admite
    # una diferencia de hasta 0,05 puntos.
    espana = participacion(
        participacion_2023["votantes_cer"].sum(),
        participacion_2023["censo_cer"].sum(),
    )
    assert espana == pytest.approx(70.40, abs=0.05)


@necesita_zip
def test_participacion_toledo(participacion_2023):
    # 542.567 electores y 392.988 votantes en total (BOE), menos el
    # CERA de Toledo: 13.256 electores y 1.711 votantes.
    toledo = participacion_2023[participacion_2023["provincia"] == "45"].iloc[0]
    assert toledo["censo_cer"] == 542567 - 13256
    assert toledo["votantes_cer"] == 392988 - 1711


@necesita_zip
def test_indices_toledo(votos_prov):
    indices = indices_provincias(votos_prov)
    toledo = indices[indices["provincia"] == "45"].iloc[0]
    # Escaños PP 3, PSOE 2, VOX 1: 1 / ((3/6)² + (2/6)² + (1/6)²)
    # = 36 / 14.
    assert toledo["nep_escanos"] == pytest.approx(36 / 14)
    # Votos y Gallagher de Toledo, calculados paso a paso en la
    # sesión 5 (porcentajes sobre votos a candidaturas).
    assert toledo["nep_votos"] == pytest.approx(3.3486, abs=0.0001)
    assert toledo["gallagher"] == pytest.approx(10.50, abs=0.01)


@necesita_zip
def test_indices_52_provincias(votos_prov):
    indices = indices_provincias(votos_prov)
    assert len(indices) == 52
    # El número efectivo nunca baja de 1.
    assert (indices["nep_votos"] >= 1).all()
    assert (indices["nep_escanos"] >= 1).all()


@necesita_zip
def test_nacional_coincide_con_boe(nacional):
    # BOE-A-2023-18907, cuadro II, total estatal. El BOE da el PSC
    # aparte (1.221.335 votos, 19 escaños); con la cabecera nacional
    # se suma al PSOE (6.600.383 votos, 102 escaños).
    boe = {
        "PP": (8160837, 137),
        "PSOE": (6600383 + 1221335, 102 + 19),
        "VOX": (3057000, 33),
        "SUMAR": (3044996, 31),
        "ERC": (466020, 7),
        "JxCAT - JUNTS": (395429, 7),
        "EH Bildu": (335129, 6),
        "EAJ-PNV": (277289, 5),
        "B.N.G.": (153995, 1),
        "CCa": (116363, 1),
        "U.P.N.": (52188, 1),
    }
    por_siglas = nacional.set_index("siglas")
    for siglas, (votos, escanos) in boe.items():
        assert por_siglas.loc[siglas, "votos"] == votos
        assert por_siglas.loc[siglas, "escanos"] == escanos


@necesita_zip
def test_nacional_totales(nacional):
    # BOE, cuadro I: 24.487.414 votos a candidaturas.
    assert nacional["votos"].sum() == 24487414
    assert nacional["escanos"].sum() == 350


@necesita_zip
def test_indices_nacionales_en_rango(nacional):
    # Sin cifra publicada para 2023: solo se comprueba que los valores
    # son posibles. El número efectivo según escaños es menor que según
    # votos porque D'Hondt favorece a los partidos grandes.
    indices = indices_nacionales(nacional)
    assert 1 <= indices["nep_escanos"] < indices["nep_votos"]
    assert indices["gallagher"] > 0
