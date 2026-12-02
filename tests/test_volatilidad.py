"""Tests de la volatilidad de Pedersen y de la tabla de equivalencias.

La fórmula se comprueba con casos calculados a mano; la tabla de
equivalencias, con su cobertura y su coherencia con los ficheros de
Interior; y la versión B de 2019 a 2023, con la descomposición
publicada por Emanuele (ver docs/fuentes.md).
"""

from pathlib import Path

import pytest

from estudio.indices.basicos import pedersen
from estudio.indices.por_territorio import agregar_nacional
from estudio.indices.volatilidad import (
    descomponer_volatilidad,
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
def test_sumar_version_b_suma_sus_antecesores(equivalencias, nacionales):
    # En la versión B, el grupo SUMAR de 2019 es la suma de Unidas
    # Podemos, En Comú Podem, En Común-UP, Más País-Equo, Más País,
    # Més Compromís, Más País-Chunta Aragonesista-Equo y Chunta
    # Aragonesista (estas dos, añadidas el 02/12/2026).
    grupos = votos_por_grupo(nacionales["201911"], equivalencias, "201911", "b")
    assert grupos["SUMAR"] == (
        2381960 + 549173 + 188231 + 330345 + 52478 + 176287 + 23196 + 2000
    )


@necesita_zips
def test_volatilidad_2019_2023(equivalencias, nacionales):
    vol = volatilidad_nacional(
        nacionales["201911"], nacionales["202307"], equivalencias,
        "201911", "202307",
    )
    # La versión estricta da más volatilidad que la de continuación:
    # trata como nuevos a SUMAR, CCa, NC-bc, UPN y PDeCAT-E-CiU.
    assert 0 < vol["b"] < vol["a"] < 100


# ---------------------------------------------------------------------
# Descomposición y comparación con Emanuele
# ---------------------------------------------------------------------

def test_descomposicion_caso_a_mano():
    # A: 60 % -> 50 % (por encima del 1 % en las dos: alteración, 5).
    # B: 39,5 % -> 49,5 % (alteración, 5).
    # C: 0,5 % -> 0 % (por debajo en las dos: otros, 0,25).
    # D: 0 % -> 0,5 % (otros, 0,25).
    partes = descomponer_volatilidad(
        {"A": 600, "B": 395, "C": 5}, {"A": 500, "B": 495, "D": 5}
    )
    assert partes["alteracion"] == pytest.approx(10)
    assert partes["otros"] == pytest.approx(0.5)
    assert partes["regeneracion"] == pytest.approx(0)
    assert partes["total"] == pytest.approx(10.5)


def test_descomposicion_partido_que_entra():
    # B pasa del 0 % al 20 %: entra en el sistema (regeneración, 10).
    # A pierde 20 puntos y sigue dentro (alteración, 10).
    partes = descomponer_volatilidad({"A": 100}, {"A": 80, "B": 20})
    assert partes["regeneracion"] == pytest.approx(10)
    assert partes["alteracion"] == pytest.approx(10)


@necesita_zips
def test_descomposicion_suma_lo_mismo_que_pedersen(equivalencias, nacionales):
    for version in ["a", "b"]:
        antes = votos_por_grupo(nacionales["201911"], equivalencias, "201911", version)
        despues = votos_por_grupo(nacionales["202307"], equivalencias, "202307", version)
        partes = descomponer_volatilidad(antes, despues)
        assert partes["total"] == pytest.approx(pedersen(antes, despues))


# Criterio de Emanuele para el PDeCAT de 2023: solo cuenta como
# escisión la decidida formalmente por un órgano del partido, y la
# separación de 2020 fue por bajas individuales. Para él es un partido
# nuevo. Este estudio, siguiendo el pre-registro (escisiones como
# continuación en la versión B), lo suma a JUNTS (docs/decisiones.md,
# 02/12/2026). Para comparar lo mismo con lo mismo, el test aplica el
# criterio de Emanuele en ese único caso.
CRITERIO_EMANUELE_2023 = {"000055": "PDECAT"}

# Emanuele compara los partidos «hasta el 0,1 %» (libro de códigos).
# Más País-Chunta Aragonesista-Equo (0,096 %) y Chunta Aragonesista
# (0,008 %) de 2019 están por debajo: él no los empareja con SUMAR.
# Este estudio sí, por la regla de la versión B (docs/decisiones.md,
# 02/12/2026). El test aplica su criterio solo a esas dos filas.
CRITERIO_EMANUELE_2019 = {"000051": "MAS PAIS-CHA-EQUO", "000015": "CHA"}


@necesita_zips
def test_junts_version_b_suma_el_pdecat(equivalencias, nacionales):
    # En la versión B, JUNTS 2023 incluye a PDeCAT-E-CiU (32.016 votos).
    grupos = votos_por_grupo(nacionales["202307"], equivalencias, "202307", "b")
    assert grupos["JUNTS"] == 395429 + 32016
    assert "PDECAT" not in grupos


@necesita_zips
def test_version_b_coincide_con_emanuele(equivalencias, nacionales):
    # Emanuele, actualización 2015-2026, España, 23/07/2023:
    # regeneración 3,75; alteración 12,3; otros 1,05; total 17,1.
    # Tolerancias (docs/decisiones.md, 02/12/2026, fijadas conociendo
    # ya el total publicado):
    # - regeneración y alteración: 0,05, el paso de redondeo con el que
    #   publica Emanuele. Son los componentes que dependen de la tabla
    #   de equivalencias.
    # - total: 0,5. La diferencia está en los partidos por debajo del
    #   1 % en las dos elecciones: contamos como nuevas o desaparecidas
    #   las candidaturas de menos del 0,1 %, y Emanuele compara solo
    #   hasta el 0,1 %.
    antes = votos_por_grupo(
        nacionales["201911"], equivalencias, "201911", "b",
        cambios=CRITERIO_EMANUELE_2019,
    )
    despues = votos_por_grupo(
        nacionales["202307"], equivalencias, "202307", "b",
        cambios=CRITERIO_EMANUELE_2023,
    )
    partes = descomponer_volatilidad(antes, despues)
    assert partes["regeneracion"] == pytest.approx(3.75, abs=0.05)
    assert partes["alteracion"] == pytest.approx(12.3, abs=0.05)
    assert partes["total"] == pytest.approx(17.1, abs=0.5)
