"""Tests de la comparación provisional-definitivo de 2023."""

import pytest

from estudio.exploratorio.provisional_definitivo_2023 import WAYBACK, ZIP_2023, comparar

pytestmark = pytest.mark.skipif(not (WAYBACK.exists() and ZIP_2023.exists()),
                                reason="Faltan la captura del Wayback o el ZIP de 2023")


@pytest.fixture(scope="module")
def resultado():
    return comparar()


def test_350_escanos_en_las_dos_versiones(resultado):
    t, _ = resultado
    assert t["escanos_pro"].sum() == 350
    assert t["escanos_def"].sum() == 350


def test_todas_las_candidaturas_emparejadas(resultado):
    _, s = resultado
    assert s["pct_voto_definitivo_emparejado"].iloc[0] == pytest.approx(100)


def test_un_escano_pasa_del_psoe_al_pp(resultado):
    # Con el voto exterior, Madrid da un escaño más al PP y uno menos al PSOE.
    t, s = resultado
    d = dict(zip(t["siglas"], t["dif_escanos"]))
    assert d["PP"] == 1 and d["PSOE"] == -1
    assert s["escanos_que_cambian"].iloc[0] == 1
