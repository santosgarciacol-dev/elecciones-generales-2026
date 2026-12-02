"""Tests de la sensibilidad municipal de H2.

- La regresión recupera un coeficiente conocido en datos inventados.
- La regla de H2 da el veredicto correcto en los casos límite.
- Las poblaciones municipales del INE suman el total de cada provincia
  (se salta si faltan los ficheros del INE).
"""

# numpy: números aleatorios para los datos inventados.
import numpy as np
# pandas: tablas de datos.
import pandas as pd
# pytest: el marco de tests.
import pytest

# Funciones del módulo que se prueba.
from estudio.modelos.h2_municipal import (
    PADRON, ajustar, leer_padron, porcentajes_edad, totales_provincia, veredicto,
)


def datos_inventados(n=400, semilla=1):
    """Municipios inventados con un efecto conocido de 0,08 puntos de
    cambio por punto de población de 18 a 34 (0,8 por 10 puntos)."""
    # Generador de números aleatorios con semilla fija (resultado repetible).
    rng = np.random.default_rng(semilla)
    # Tabla con las variables explicativas.
    d = pd.DataFrame({
        # % de 18 a 34 entre 10 y 30.
        "pct_18_34": rng.uniform(10, 30, n),
        # Participación de 2023 entre 55 y 85.
        "participacion_2023": rng.uniform(55, 85, n),
        # Renta en miles de euros entre 20 y 60.
        "renta_miles": rng.uniform(20, 60, n),
        # Tres tramos de tamaño.
        "tramo": pd.Categorical(rng.choice(["a", "b", "c"], n), categories=["a", "b", "c"]),
        # Censo (peso) entre 100 y 10.000.
        "censo_2026": rng.integers(100, 10000, n),
        # Veinte provincias inventadas.
        "provincia": rng.integers(1, 21, n).astype(str),
    })
    # Efecto de cada tramo (el tramo "a" es la referencia).
    efecto_tramo = d["tramo"].map({"a": 0.0, "b": 1.0, "c": 2.0}).astype(float)
    # Variable dependiente con coeficientes conocidos y un error pequeño.
    d["cambio_puntos"] = (5 + 0.08 * d["pct_18_34"] - 0.3 * d["participacion_2023"]
                          + 0.05 * d["renta_miles"] + efecto_tramo
                          + rng.normal(0, 0.2, n))
    # Devuelve los datos.
    return d


def test_recupera_el_coeficiente_conocido():
    # Ajuste sobre los datos inventados.
    res, n, grupos = ajustar(datos_inventados())
    # Se usan todas las filas y las veinte provincias.
    assert n == 400 and grupos == 20
    # El coeficiente de interés es 0,08 (con un margen pequeño).
    assert res.params["pct_18_34"] == pytest.approx(0.08, abs=0.005)
    # Los controles también se recuperan.
    assert res.params["participacion_2023"] == pytest.approx(-0.3, abs=0.005)
    # La ficticia del tramo "c" vale 2 (la referencia es "a").
    assert res.params["tramo_c"] == pytest.approx(2.0, abs=0.1)
    # El intervalo al 95 % contiene el valor verdadero.
    inf, sup = res.conf_int().loc["pct_18_34"]
    # Comprobación del intervalo.
    assert inf < 0.08 < sup


def test_regla_de_h2():
    # Efecto 0,6 con intervalo por encima de 0: apoya.
    assert veredicto(0.6, 0.1, 1.1) == "apoya"
    # Efecto justo en 0,5 con intervalo por encima de 0: apoya.
    assert veredicto(0.5, 0.01, 0.99) == "apoya"
    # Intervalo entero por debajo de 0,5: refuta.
    assert veredicto(0.2, -0.1, 0.49) == "refuta"
    # Efecto grande pero intervalo que toca el 0: no concluyente.
    assert veredicto(0.8, -0.1, 1.7) == "no concluyente"
    # Intervalo por encima de 0 pero efecto menor que 0,5: no concluyente.
    assert veredicto(0.4, 0.1, 0.7) == "no concluyente"


def test_porcentajes_edad():
    # Un municipio inventado de 1.000 habitantes.
    p = pd.DataFrame({"pob_total": [1000], "pob_15_19": [50], "pob_20_24": [60],
                      "pob_25_29": [70], "pob_30_34": [80]})
    # Se calculan los porcentajes.
    p = porcentajes_edad(p)
    # 20-34: 60 + 70 + 80 = 210 -> 21 %.
    assert p.loc[0, "pct_20_34"] == pytest.approx(21.0)
    # 18-34: 210 + 0,4 x 50 = 230 -> 23 %.
    assert p.loc[0, "pct_18_34"] == pytest.approx(23.0)


@pytest.mark.skipif(not any(PADRON.glob("censo_anual_*.json")),
                    reason="Faltan los ficheros del INE (Censo anual por edad)")
def test_poblacion_municipal_suma_la_provincial():
    # Población por municipio.
    p = leer_padron()
    # Hay datos de las 52 provincias.
    assert p["municipio_ine"].str[:2].nunique() == 52
    # Ningún municipio sin población total.
    assert p["pob_total"].notna().all()
    # Suma de los municipios de cada provincia.
    suma = p.groupby(p["municipio_ine"].str[:2])["pob_total"].sum()
    # Totales de provincia del INE.
    prov = totales_provincia()
    # Coinciden exactamente.
    assert (suma.sort_index() == prov.loc[suma.index].sort_index()).all()
