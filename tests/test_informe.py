"""Tests del formato de cifras y del montaje del informe."""

from estudio.informe.formato import intervalo, numero, porcentaje, puntos, tabla_markdown
from estudio.informe.montar import montar


def test_numero_coma_decimal_y_punto_de_millar():
    assert numero(24487414, 0) == "24.487.414"
    assert numero(33.333, 1) == "33,3"
    assert numero(1234.5678, 2) == "1.234,57"


def test_porcentaje_y_puntos():
    assert porcentaje(0.08288) == "8,3 %"
    assert puntos(0.024) == "+2,4"
    assert puntos(-0.061) == "-6,1"


def test_intervalo():
    assert intervalo(0.0075, 0.0398) == "[0,8; 4,0]"


def test_tabla_markdown():
    t = tabla_markdown(["A", "B"], [["1", "2"]])
    assert t.splitlines() == ["| A | B |", "|---|---|", "| 1 | 2 |"]


def test_montar_incluye_piezas_y_numera_tablas(tmp_path):
    capitulos = tmp_path / "capitulos"
    generado = tmp_path / "generado"
    capitulos.mkdir()
    generado.mkdir()
    (capitulos / "01_a.md").write_text("Texto (Tabla @).\n\n**Tabla @**\nuna\n", encoding="utf-8")
    (capitulos / "02_b.md").write_text("<!-- incluir: pieza.md -->", encoding="utf-8")
    (generado / "pieza.md").write_text("Ver la Tabla @.\n\n**Tabla @**\ndos\n", encoding="utf-8")
    texto = montar(capitulos, generado)
    # La referencia de cada texto toma el número de la tabla que le sigue.
    assert "Texto (Tabla 1)." in texto
    assert "**Tabla 1**" in texto
    assert "Ver la Tabla 2." in texto
    assert "**Tabla 2**" in texto
    assert "incluir" not in texto
