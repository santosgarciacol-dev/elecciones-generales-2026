"""Tests del avance EXPLORATORIO de H1 y H7a por municipios (2023→2026).

Comprueban que las tablas de entrada de lphom tienen los mismos
municipios en los dos años, que sus sumas cuadran con los totales
nacionales (2023: votantes de las mesas sin CERA; 2026: votantes
provisionales del JSON nacional) y que las filas de la matriz de
proporciones suman 1. Se saltan si faltan los datos.
"""

import pandas as pd
import pytest

from estudio.trasvases.municipal_2023_2026 import (
    JSON_2026, NACIONAL_2026, SALIDA, ZIP_2023, comprobar_sumas, tablas,
    totales_nacionales_2023, totales_nacionales_2026,
)

# Todos los tests de este fichero necesitan los datos de Interior.
pytestmark = pytest.mark.skipif(
    not (ZIP_2023.exists() and NACIONAL_2026.exists()
         and (JSON_2026 / "provincia_01_municipios.json").exists()),
    reason="Faltan los datos de 2023 o los provisionales de 2026",
)


@pytest.fixture(scope="module")
def tablas_municipales():
    # scope="module": las tablas se construyen una sola vez para todo el fichero.
    return tablas()


def test_mismos_municipios(tablas_municipales):
    origen, destino, _ = tablas_municipales
    # Mismo índice (mismos municipios y en el mismo orden).
    assert origen.index.equals(destino.index)
    # Ningún municipio con censo 0 en 2026.
    assert (destino.sum(axis=1) > 0).all()


def test_sumas_2023(tablas_municipales):
    origen, _, excluidos = tablas_municipales
    votantes, por_categoria = totales_nacionales_2023()
    # comprobar_sumas lanza un error si algo no cuadra.
    informe = comprobar_sumas(origen, excluidos, 2023, votantes, por_categoria)
    assert (informe["diferencia"] == 0).all()
    # Cifra conocida: votantes de 2023 sin CERA en los ficheros de mesa.
    assert votantes == 24_744_222


def test_sumas_2026(tablas_municipales):
    _, destino, excluidos = tablas_municipales
    votantes, por_categoria = totales_nacionales_2026()
    informe = comprobar_sumas(destino, excluidos, 2026, votantes, por_categoria)
    assert (informe["diferencia"] == 0).all()
    # El único municipio excluido (censo 0) no tiene votantes en 2026,
    # así que la tabla suma exactamente el total provisional.
    assert int(destino.drop(columns="ABSTENCION").sum().sum()) == votantes


@pytest.mark.skipif(
    not (SALIDA / "lphom_proporciones.csv").exists(),
    reason="No se ha ejecutado estudio.trasvases.municipal_2023_2026",
)
def test_filas_de_proporciones_suman_1():
    prop = pd.read_csv(SALIDA / "lphom_proporciones.csv", index_col=0)
    # Cada fila (opción de 2023) reparte el 100 % de sus votantes.
    assert ((prop.sum(axis=1) - 1).abs() < 1e-9).all()
