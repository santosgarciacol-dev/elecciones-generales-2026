"""Tests del reparto de escaños por la ley D'Hondt.

Dos grupos:
- Reglas de la ley (art. 163 de la LOREG) con casos pequeños.
  No necesitan datos y se ejecutan siempre.
- Resultado oficial de julio de 2023: el reparto calculado tiene
  que coincidir con los escaños oficiales del fichero 08 de
  Interior. Se saltan si no está el ZIP (ver docs/fuentes.md).
"""

from pathlib import Path

import pytest

from estudio.escanos.dhondt import repartir_dhondt, repartir_provincias
from estudio.leer.interior import (
    leer_candidaturas,
    leer_totales_provincia,
    leer_votos_provincia,
)

RAIZ = Path(__file__).resolve().parents[1]
ZIP_2023 = (
    RAIZ / "datos" / "originales" / "interior"
    / "congreso_202307" / "02202307_MESA.zip"
)

# Solo para los tests que usan datos (se pone encima de cada uno).
necesita_zip = pytest.mark.skipif(
    not ZIP_2023.exists(),
    reason="Falta el ZIP de Interior de 2023 (ver docs/fuentes.md)",
)


# ---------------------------------------------------------------------
# Reglas de la ley
# ---------------------------------------------------------------------

def test_ejemplo_de_la_loreg():
    # Ejemplo del art. 163.1 de la LOREG: 8 escaños, 480.000 votos
    # válidos. Resultado según la ley: A 4, B 2, C 1, D 1.
    votos = {
        "A": 168000, "B": 104000, "C": 72000,
        "D": 64000, "E": 40000, "F": 32000,
    }
    assert repartir_dhondt(votos, 8, 0) == {
        "A": 4, "B": 2, "C": 1, "D": 1, "E": 0, "F": 0,
    }


def test_barrera_deja_fuera_aunque_el_cociente_gane():
    # B tiene el 2,82 %. Sin barrera ganaría un escaño
    # (2900 es más que 100000 / 40 = 2500), pero no llega al 3 %.
    assert repartir_dhondt({"A": 100000, "B": 2900}, 40, 0) == {
        "A": 40, "B": 0,
    }


def test_barrera_justo_en_el_3_por_ciento_entra():
    # 3000 de 100000 votos válidos es el 3 % justo: «al menos el 3 %».
    assert repartir_dhondt({"A": 97000, "B": 3000}, 40, 0) == {
        "A": 39, "B": 1,
    }


def test_votos_en_blanco_cuentan_para_la_barrera():
    # Válidos = 97000 + 2999 + 1 en blanco = 100000. El 3 % son 3000
    # y B tiene 2999: queda fuera por el voto en blanco.
    assert repartir_dhondt({"A": 97000, "B": 2999}, 40, 1) == {
        "A": 40, "B": 0,
    }


def test_empate_de_cociente_gana_la_mas_votada():
    # Segundo escaño: A / 2 = 42000 y B / 1 = 42000. Gana A, que
    # tiene más votos totales (art. 163.1.d).
    assert repartir_dhondt({"A": 84000, "B": 42000}, 2, 0) == {
        "A": 2, "B": 0,
    }


def test_empate_total_da_error():
    # Mismo cociente y mismos votos por el último escaño: la ley
    # manda sorteo y la función no decide por su cuenta.
    with pytest.raises(ValueError):
        repartir_dhondt({"A": 50000, "B": 50000}, 1, 0)


def test_empate_total_sin_disputa_no_da_error():
    # Mismos votos, pero hay escaño para las dos.
    assert repartir_dhondt({"A": 50000, "B": 50000}, 2, 0) == {
        "A": 1, "B": 1,
    }


# ---------------------------------------------------------------------
# Resultado oficial de julio de 2023
# ---------------------------------------------------------------------

@pytest.fixture(scope="module")
def votos_prov():
    return leer_votos_provincia(ZIP_2023)


@pytest.fixture(scope="module")
def reparto(votos_prov):
    return repartir_provincias(votos_prov, leer_totales_provincia(ZIP_2023))


@necesita_zip
def test_reparto_suma_350(reparto):
    assert reparto["escanos"].sum() == 350


@necesita_zip
def test_toledo(reparto):
    # Toledo, 6 escaños: PP 3, PSOE 2, VOX 1 (BOE-A-2023-18907).
    candidaturas = leer_candidaturas(ZIP_2023)
    toledo = reparto[reparto["provincia"] == "45"].merge(
        candidaturas[["cod_cand", "siglas"]], on="cod_cand"
    )
    con_escano = toledo[toledo["escanos"] > 0]
    assert dict(zip(con_escano["siglas"], con_escano["escanos"])) == {
        "PP": 3, "PSOE": 2, "VOX": 1,
    }


@necesita_zip
def test_coincide_con_el_oficial_en_todas_las_provincias(reparto, votos_prov):
    # Escaños calculados frente a los oficiales (columna candidatos
    # del fichero 08), provincia por provincia y candidatura por
    # candidatura. Las filas que no coinciden se guardan en
    # "distintas"; tiene que quedar vacía.
    comparacion = reparto.merge(
        votos_prov[["provincia", "cod_cand", "candidatos"]],
        on=["provincia", "cod_cand"],
        how="outer",
        indicator=True,
    )
    assert len(comparacion) == 550
    assert (comparacion["_merge"] == "both").all()
    distintas = comparacion[comparacion["escanos"] != comparacion["candidatos"]]
    assert distintas.empty
