"""Tests de la preparación de la inferencia ecológica 2019→2023.

Comprueban las piezas, no el resultado de lphom: que la armonización
reparte todo el censo en unidades iguales en las dos elecciones, que las
categorías y la agregación conservan los totales oficiales, que el
lector del CIS lee el fichero entero y que la comparación calcula bien
con casos hechos a mano.
"""

from pathlib import Path

import pandas as pd
import pytest

from estudio.indices.volatilidad import leer_equivalencias
from estudio.leer.cis import leer_3420
from estudio.leer.interior import (
    leer_candidaturas, leer_mesas, leer_votos, leer_votos_provincia,
)
from estudio.trasvases.agregar import votos_por_unidad
from estudio.trasvases.armonizar import _cumple, censo_por_seccion, unidades
from estudio.trasvases.categorias import categorias_candidaturas
from estudio.trasvases.comparar import CIS_2019, CIS_2023, comparar, matriz_cis

RAIZ = Path(__file__).resolve().parents[1]
INTERIOR = RAIZ / "datos" / "originales" / "interior"
ZIP_2019 = INTERIOR / "congreso_201911" / "02201911_MESA.zip"
ZIP_2023 = INTERIOR / "congreso_202307" / "02202307_MESA.zip"
ZIP_CIS = RAIZ / "datos" / "originales" / "cis" / "3420" / "MD3420.zip"
EQUIVALENCIAS = RAIZ / "datos" / "equivalencias" / "candidaturas_2019_2023.csv"

necesita_interior = pytest.mark.skipif(
    not (ZIP_2019.exists() and ZIP_2023.exists()),
    reason="Faltan los ZIP de Interior de 2019 o 2023 (ver docs/fuentes.md)",
)
necesita_cis = pytest.mark.skipif(
    not ZIP_CIS.exists(), reason="Falta el ZIP del CIS 3420 (ver docs/fuentes.md)"
)


# ---------------------------------------------------------------------
# Armonización con casos hechos a mano
# ---------------------------------------------------------------------

def test_armonizacion_caso_a_mano():
    # Distrito 2800101: la sección 001 cambia un 10 % (unidad propia);
    # la 002 se parte en 002 y 003 (resto del distrito).
    antes = pd.Series({"2800101001": 1000, "2800101002": 2000})
    despues = pd.Series({"2800101001": 1100, "2800101002": 1000, "2800101003": 1050})
    u = unidades(antes, despues, umbral=0.20)
    a = dict(zip(u["seccion_ine"] + u["momento"], u["unidad"]))
    assert a["2800101001antes"] == "S2800101001"
    assert a["2800101002antes"] == "D2800101"
    assert a["2800101002despues"] == "D2800101"
    assert a["2800101003despues"] == "D2800101"


def test_armonizacion_seccion_nueva_agrupa_el_municipio():
    # Una sección nueva en 2023 en un municipio cuyas secciones de 2019
    # cumplen todas: el municipio entero forma una unidad (paso 4).
    antes = pd.Series({"2800101001": 1000, "2800101002": 1000})
    despues = pd.Series({"2800101001": 900, "2800101002": 900, "2800102001": 300})
    u = unidades(antes, despues, umbral=0.20)
    assert set(u["unidad"]) == {"M28001"}


# ---------------------------------------------------------------------
# Datos reales
# ---------------------------------------------------------------------

@pytest.fixture(scope="module")
def datos():
    eq = leer_equivalencias(EQUIVALENCIAS)
    resultado = {}
    for eleccion, ruta in [("201911", ZIP_2019), ("202307", ZIP_2023)]:
        resultado[eleccion] = {
            "mesas": leer_mesas(ruta),
            "votos": leer_votos(ruta),
            "votos_prov": leer_votos_provincia(ruta),
            "categorias": categorias_candidaturas(
                leer_candidaturas(ruta), leer_votos_provincia(ruta), eq, eleccion
            ),
        }
    return resultado


@pytest.fixture(scope="module")
def tabla_unidades(datos):
    return unidades(
        censo_por_seccion(datos["201911"]["mesas"]),
        censo_por_seccion(datos["202307"]["mesas"]),
    )


@necesita_interior
def test_unidades_iguales_en_las_dos_elecciones(tabla_unidades):
    antes = set(tabla_unidades.loc[tabla_unidades["momento"] == "antes", "unidad"])
    despues = set(tabla_unidades.loc[tabla_unidades["momento"] == "despues", "unidad"])
    assert antes == despues
    assert len(antes) == 35323


@necesita_interior
def test_secciones_propias_cumplen_el_umbral(datos, tabla_unidades):
    antes = censo_por_seccion(datos["201911"]["mesas"])
    despues = censo_por_seccion(datos["202307"]["mesas"])
    propias = tabla_unidades.loc[
        tabla_unidades["unidad"].str.startswith("S"), "seccion_ine"
    ].unique()
    assert _cumple(antes[propias], despues[propias], 0.20).all()


@necesita_interior
def test_agregacion_conserva_los_totales(datos, tabla_unidades):
    # Sin el CERA: la suma de cada tabla es el censo de residentes en
    # España, y los votos a candidaturas coinciden con las mesas.
    for eleccion, momento in [("201911", "antes"), ("202307", "despues")]:
        d = datos[eleccion]
        t = votos_por_unidad(
            d["mesas"], d["votos"], d["categorias"], tabla_unidades, momento
        )
        reales = d["mesas"][~d["mesas"]["es_cera"]]
        assert t.to_numpy().sum() == reales["censo_escrutinio"].sum()
        candidaturas = t.drop(columns=["BLANCO_NULO", "ABSTENCION"])
        assert candidaturas.to_numpy().sum() == reales["votos_candidaturas"].sum()
        assert (t >= 0).all().all()


@necesita_interior
def test_categorias(datos):
    cat_2019 = datos["201911"]["categorias"]
    cat_2023 = datos["202307"]["categorias"]
    # Cs solo existe en 2019.
    assert "CS" in cat_2019.values()
    assert "CS" not in cat_2023.values()
    # El PSC va con el PSOE; ERC es territorial; PACMA, de toda España, otros.
    assert cat_2023["000047"] == "PSOE"
    assert cat_2023["000050"] == "TERRITORIAL"
    assert cat_2023["000007"] == "OTROS"
    # Más País-CHA-Equo (2019) va a la izquierda del PSOE.
    assert cat_2019["000051"] == "IZQUIERDA"


# ---------------------------------------------------------------------
# CIS y comparación
# ---------------------------------------------------------------------

@necesita_cis
def test_lector_cis():
    cis = leer_3420(ZIP_CIS)
    # Ficha técnica: 10.101 entrevistas; el peso medio es 1.
    assert len(cis) == 10101
    assert cis["peso"].mean() == pytest.approx(1, abs=0.001)
    assert cis["provincia"].str.len().eq(2).all()


def test_matriz_cis_caso_a_mano():
    # Dos entrevistas PP->PP (peso 1 y 3) y una PP->VOX (peso 1):
    # PP->PP = 4/5. «No recuerda» (9998) queda fuera.
    cis = pd.DataFrame({
        "recuerdo_2019": [2, 2, 2, 9998],
        "voto_2023": [2, 2, 3, 2],
        "peso": [1.0, 3.0, 1.0, 1.0],
    })
    prop, n = matriz_cis(cis)
    assert prop.loc["PP", "PP"] == pytest.approx(0.8)
    assert prop.loc["PP", "VOX"] == pytest.approx(0.2)
    assert n["PP"] == 3


def test_comparar_caso_a_mano():
    # lphom: PP 90 % PP y 10 % bajas; sin bajas, 100 % PP.
    # CIS: 80 % PP y 20 % VOX. Diferencias: +20 y -20; media 20.
    prop_lphom = pd.DataFrame({"PP": [0.9], "VOX": [0.0], "NET_EXITS": [0.1]}, index=["PP"])
    votos_lphom = prop_lphom * 1000
    prop_cis = pd.DataFrame({"PP": [0.8], "VOX": [0.2]}, index=["PP"])
    diferencias, media = comparar(prop_lphom, votos_lphom, prop_cis)
    assert diferencias.loc["PP", "PP"] == pytest.approx(20)
    assert diferencias.loc["PP", "VOX"] == pytest.approx(-20)
    assert media == pytest.approx(20)


def test_correspondencias_cis_usan_las_categorias_de_la_matriz():
    validas = {
        "PP", "PSOE", "VOX", "IZQUIERDA", "CS", "TERRITORIAL", "OTROS",
        "BLANCO_NULO", "ABSTENCION", "NET_ENTRIES",
    }
    assert set(CIS_2019.values()) <= validas
    assert set(CIS_2023.values()) <= validas - {"CS", "NET_ENTRIES"}


# ---------------------------------------------------------------------
# Agrupación por distrito solo por falta de memoria
# ---------------------------------------------------------------------
# Estos tests no ejecutan R: sustituyen ejecutar_lphom por una función
# falsa (monkeypatch) que lanza el error que se quiere probar.

import subprocess

from estudio.trasvases import ejecutar as modulo_ejecutar


def _tablas_prueba():
    indice = pd.Index(["S2800101001", "S2800101002"], name="unidad")
    tabla = pd.DataFrame({"PP": [10, 20], "ABSTENCION": [5, 5]}, index=indice)
    return tabla, tabla.copy()


def _resultado_falso():
    votos = pd.DataFrame({"PP": [30.0]}, index=["PP"])
    return {"votos": votos, "proporciones": votos / 30, "resumen": pd.DataFrame({"HETe": [0.0]})}


def test_error_de_r_que_no_es_memoria_no_se_tapa(monkeypatch, tmp_path):
    def falla(*args, **kwargs):
        raise subprocess.CalledProcessError(1, "Rscript", stderr="Error: stopifnot falló")
    monkeypatch.setattr(modulo_ejecutar, "ejecutar_lphom", falla)
    origen, destino = _tablas_prueba()
    with pytest.raises(subprocess.CalledProcessError):
        modulo_ejecutar.ejecutar_por_provincia(origen, destino, tmp_path, "prueba")


def test_error_de_memoria_agrupa_y_guarda_el_motivo(monkeypatch, tmp_path):
    llamadas = []

    def falla_la_primera(*args, **kwargs):
        llamadas.append(1)
        if len(llamadas) == 1:
            raise subprocess.CalledProcessError(
                1, "Rscript", stderr="Error: cannot allocate vector of size 12.0 Gb\n"
            )
        return _resultado_falso()

    monkeypatch.setattr(modulo_ejecutar, "ejecutar_lphom", falla_la_primera)
    origen, destino = _tablas_prueba()
    r = modulo_ejecutar.ejecutar_por_provincia(origen, destino, tmp_path, "prueba")
    fila = r["provincias"].iloc[0]
    assert bool(fila["agrupada_por_distrito"])
    assert "cannot allocate" in fila["motivo_agrupacion"]
    # Las dos secciones del distrito 2800101 quedan en una unidad.
    assert fila["unidades"] == 1
