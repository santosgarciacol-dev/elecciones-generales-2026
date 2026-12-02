"""Tests de la serie de participación de H9.

Comparan con cifras publicadas:
- participación sobre el censo total en 1977 (78,83 %) y 1982 (79,97 %):
  García-Guereta (2017), «Las elecciones generales en España 1977-2016»,
  Ministerio del Interior, p. 48;
- participación de 2023 sin el voto exterior: 70,40 % (pre-registro,
  sección 1, punto 4).
Los ZIP no están en git: si faltan, los tests se saltan.
"""

import pytest

from estudio.indices.serie_participacion import ELECCIONES, _zip, serie

pytestmark = pytest.mark.skipif(
    not all(_zip(e).exists() for e in ELECCIONES),
    reason="Faltan ZIP de Interior de la serie histórica (ver docs/fuentes.md)",
)


@pytest.fixture(scope="module")
def s():
    return serie().set_index("eleccion")


def test_total_coincide_con_interior(s):
    assert round(s.loc["197706", "participacion_total"], 2) == 78.83
    assert round(s.loc["198210", "participacion_total"], 2) == 79.97


def test_2023_sin_cera(s):
    assert abs(s.loc["202307", "participacion_cer"] - 70.40) < 0.02


def test_cer_menor_que_total_desde_1986(s):
    # Sin el CERA, que vota muy poco, la participación sobre el CER es
    # mayor que la del censo total.
    desde_1986 = [e for e in ELECCIONES if e >= "198606"]
    assert (s.loc[desde_1986, "participacion_cer"] > s.loc[desde_1986, "participacion_total"]).all()


def test_saltos_homogeneos_desde_1989(s):
    homogeneos = s.index[s["salto_homogeneo"]].tolist()
    assert homogeneos[0] == "198910"
    assert "202611" in homogeneos
