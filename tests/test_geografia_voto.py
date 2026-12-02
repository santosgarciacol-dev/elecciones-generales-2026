"""Tests del análisis exploratorio de la geografía del voto.

Comprueban que las sumas por municipio y por distrito cuadran con los
totales ya conocidos: 2026 con el total nacional provisional de la web y
2023 con las mesas sin CERA. Los tests con datos reales se saltan si
faltan los ficheros.
"""

# pandas: tablas de datos.
import pandas as pd
# pytest: el marco de tests.
import pytest

# Funciones y rutas del módulo que se prueba.
from estudio.exploratorio.geografia_voto import (
    CANDIDATURAS_2026, GRUPOS_2026, JSON_2026, ZIP_2023, a_ancho, distritos_2026,
    municipios_voto_2023, municipios_voto_2026, porcentajes, tabla_distritos,
)
# Lector de mesas de 2023 (para el total de referencia).
from estudio.leer.interior import leer_mesas
# Lectores de la web de 2026 (para el total nacional de referencia).
from estudio.leer.provisionales import (
    candidaturas, leer_json, resumen_ambito, votos_por_agrupacion,
)

# ¿Están los datos reales?
HAY_DATOS = ZIP_2023.exists() and (JSON_2026 / "nacional_1.json").exists()
# Marca para saltar los tests que necesitan los datos reales.
con_datos = pytest.mark.skipif(not HAY_DATOS, reason="Faltan los datos de 2023 o de 2026")


def test_a_ancho_y_porcentajes_con_datos_inventados():
    # Tabla larga inventada: dos municipios, total y dos grupos.
    largo = pd.DataFrame({
        "municipio_ine": ["01001", "01001", "01001", "01002", "01002"],
        "grupo": ["TOTAL", "PP", "VOX", "TOTAL", "PSOE"],
        "votos": [100, 40, 10, 50, 25],
    })
    # Se pasa a ancho.
    ancho = a_ancho(largo, "municipio_ine")
    # Los grupos sin votos en un municipio quedan a 0 (SALF, siempre).
    assert ancho.loc[ancho["municipio_ine"] == "01002", "PP"].item() == 0
    # Se añaden los sufijos que espera porcentajes().
    ancho = ancho.set_index("municipio_ine").add_suffix("_x").reset_index()
    # Porcentajes sobre el total.
    p = porcentajes(ancho, "x")
    # 40 de 100 = 40 %.
    assert p.loc[0, "pct_PP_x"] == pytest.approx(40.0)
    # 25 de 50 = 50 %.
    assert p.loc[1, "pct_PSOE_x"] == pytest.approx(50.0)


@pytest.fixture(scope="module")
def m2026():
    # Votos de 2026 por municipio (se calculan una vez para todo el módulo).
    return municipios_voto_2026()


@con_datos
def test_2026_suma_el_total_nacional(m2026):
    # Total nacional provisional de la web (sin CERA).
    nacional = leer_json(JSON_2026 / "nacional_1.json")
    # Votos a candidaturas: la suma de los municipios es el total nacional.
    assert m2026["TOTAL"].sum() == resumen_ambito(nacional)["votos_candidaturas"]
    # Votos nacionales por agrupación.
    agr = votos_por_agrupacion(nacional, candidaturas(CANDIDATURAS_2026)).set_index("agrupacion")
    # Cada grupo suma lo mismo que sus agrupaciones en el total nacional.
    for g, agrupaciones in GRUPOS_2026.items():
        # Votos nacionales del grupo.
        esperado = int(agr.reindex(agrupaciones)["votos"].fillna(0).sum())
        # Comparación exacta.
        assert m2026[g].sum() == esperado, g


@con_datos
def test_2023_suma_las_mesas_sin_cera():
    # Votos de 2023 por municipio.
    m = municipios_voto_2023()
    # Mesas sin CERA.
    mesas = leer_mesas(ZIP_2023)
    # Total de votos a candidaturas en las mesas sin CERA.
    esperado = mesas.loc[~mesas["es_cera"], "votos_candidaturas"].sum()
    # La suma de los municipios coincide.
    assert m["TOTAL"].sum() == esperado
    # SALF no se presentó en 2023.
    assert m["SALF"].sum() == 0


@con_datos
def test_distritos_suman_su_municipio(m2026):
    # Distritos de 2026.
    d = distritos_2026()
    # Suma de los distritos de cada ciudad.
    suma = d.groupby("municipio_ine")[["censo", "votantes", "TOTAL", *GRUPOS_2026]].sum()
    # Los mismos municipios en la tabla municipal.
    m = m2026.set_index("municipio_ine").loc[suma.index, suma.columns]
    # Coinciden cifra a cifra.
    pd.testing.assert_frame_equal(suma, m, check_dtype=False)


@con_datos
def test_distritos_2023_coinciden_y_suman_su_municipio():
    # Tabla de distritos con 2023.
    t, coinciden = tabla_distritos()
    # Los códigos de distrito de las mesas coinciden con los de la web.
    assert coinciden
    # Votos de 2023 por municipio.
    m = municipios_voto_2023().set_index("municipio_ine")
    # Suma de los distritos de cada ciudad, 2023.
    suma = t.groupby("municipio_ine")["TOTAL_2023"].sum()
    # Igual que el total municipal de 2023.
    assert (suma == m.loc[suma.index, "TOTAL"]).all()
