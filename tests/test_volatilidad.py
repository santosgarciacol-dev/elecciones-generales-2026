"""Tests de la volatilidad de Pedersen y de la tabla de equivalencias.

No hay cifra publicada comprobada de Pedersen entre noviembre de 2019
y julio de 2023 con estas mismas equivalencias: la fórmula se comprueba
con casos calculados a mano, y la tabla, con su cobertura y su
coherencia con los ficheros de Interior.
"""

from pathlib import Path

import pytest

from estudio.indices.basicos import pedersen
from estudio.indices.por_territorio import agregar_nacional
from estudio.indices.volatilidad import (
    leer_equivalencias,
    volatilidad_nacional,
    votos_por_grupo,
)
from estudio.leer.interior import leer_candidaturas, leer_votos_provincia

RAIZ = Path(__file__).resolve().parents[1]
CARPETA_INTERIOR = RAIZ / "datos" / "originales" / "interior"
ZIP_2019 = CARPETA_INTERIOR / "congreso_201911" / "02201911_MESA.zip"
ZIP_2023 = CARPETA_INTERIOR / "congreso_202307" / "02202307_MESA.zip"
EQUIVALENCIAS = RAIZ / "datos" / "equivalencias" / "candidaturas_2019_2023.csv"

necesita_zips = pytest.mark.skipif(
    not (ZIP_2019.exists() and ZIP_2023.exists()),
    reason="Faltan los ZIP de Interior de 2019 o 2023 (ver docs/fuentes.md)",
)


# ---------------------------------------------------------------------
# Fórmula
# ---------------------------------------------------------------------

def test_pedersen_sin_cambios_da_cero():
    assert pedersen({"A": 60, "B": 40}, {"A": 600, "B": 400}) == pytest.approx(0)


def test_pedersen_ningun_partido_repite_da_cien():
    assert pedersen({"A": 60, "B": 40}, {"C": 70, "D": 30}) == pytest.approx(100)


def test_pedersen_caso_a_mano():
    # A pasa del 60 % al 50 % y B del 40 % al 50 %:
    # (|50 - 60| + |50 - 40|) / 2 = 10.
    assert pedersen({"A": 60, "B": 40}, {"A": 50, "B": 50}) == pytest.approx(10)


def test_pedersen_partido_nuevo():
    # C es nuevo: pasa del 0 % al 20 %. A pierde 20 puntos.
    # (20 + 0 + 20) / 2 = 20.
    assert pedersen({"A": 60, "B": 40}, {"A": 40, "B": 40, "C": 20}) == pytest.approx(20)


# ---------------------------------------------------------------------
# Tabla de equivalencias y noviembre de 2019 a julio de 2023
# ---------------------------------------------------------------------

@pytest.fixture(scope="module")
def equivalencias():
    return leer_equivalencias(EQUIVALENCIAS)


@pytest.fixture(scope="module")
def nacionales():
    resultado = {}
    for eleccion, ruta in [("201911", ZIP_2019), ("202307", ZIP_2023)]:
        resultado[eleccion] = agregar_nacional(
            leer_votos_provincia(ruta), leer_candidaturas(ruta)
        )
    return resultado


def test_equivalencias_sin_huecos(equivalencias):
    columnas = ["eleccion", "cod_cand", "siglas", "grupo_a", "grupo_b", "nota"]
    assert list(equivalencias.columns) == columnas
    assert equivalencias.notna().all().all()
    # Cada candidatura aparece una sola vez por elección.
    assert not equivalencias.duplicated(["eleccion", "cod_cand"]).any()


@necesita_zips
def test_equivalencias_coinciden_con_interior(equivalencias, nacionales):
    # Cada código de la tabla existe en Interior con las mismas siglas,
    # y ninguna candidatura con el 0,1 % o más se queda fuera.
    for eleccion, nacional in nacionales.items():
        eq = equivalencias[equivalencias["eleccion"] == eleccion]
        juntas = eq.merge(nacional, on="cod_cand", suffixes=("_eq", "_interior"))
        assert len(juntas) == len(eq)
        assert (juntas["siglas_eq"] == juntas["siglas_interior"]).all()

        pct = nacional["votos"] / nacional["votos"].sum() * 100
        grandes = nacional[pct >= 0.1]
        assert grandes["cod_cand"].isin(eq["cod_cand"]).all()


@necesita_zips
def test_sumar_version_b_suma_sus_seis_antecesores(equivalencias, nacionales):
    # En la versión B, el grupo SUMAR de 2019 es la suma de Unidas
    # Podemos, En Comú Podem, En Común-UP, Más País-Equo, Más País y
    # Més Compromís.
    grupos = votos_por_grupo(nacionales["201911"], equivalencias, "201911", "b")
    assert grupos["SUMAR"] == (
        2381960 + 549173 + 188231 + 330345 + 52478 + 176287
    )


@necesita_zips
def test_volatilidad_2019_2023(equivalencias, nacionales):
    vol = volatilidad_nacional(
        nacionales["201911"], nacionales["202307"], equivalencias,
        "201911", "202307",
    )
    # La versión estricta da más volatilidad que la de continuación:
    # trata como nuevos a SUMAR, CCa, NC-bc y UPN.
    assert 0 < vol["b"] < vol["a"] < 100
