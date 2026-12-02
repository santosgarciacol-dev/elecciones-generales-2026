"""Tests de la serie histórica de la volatilidad (H9).

Se comprueban las tablas de equivalencias de cada par (formato,
cobertura del 0,1 % y coherencia con los ficheros de Interior) y la
versión B, elección a elección, con la serie publicada de Emanuele
(ver docs/fuentes.md y docs/decisiones.md, 02/12/2026).
"""

import pytest

from estudio.indices.serie_historica import (
    CARPETA_EQUIVALENCIAS,
    PARES,
    cambios_resto,
    ruta_zip,
    votos_nacionales,
)
from estudio.indices.volatilidad import (
    descomponer_volatilidad,
    leer_equivalencias,
    votos_por_grupo,
)

# Todas las elecciones de la serie, sin repetir: "197706", "197903"...
FECHAS = sorted({p[2] for p in PARES} | {p[3] for p in PARES})

necesita_zips = pytest.mark.skipif(
    not all(ruta_zip(fecha).exists() for fecha in FECHAS),
    reason="Faltan ZIP de Interior de la serie histórica (ver docs/fuentes.md)",
)

# Un identificador legible para cada par en la salida de pytest.
IDS = [p[0] for p in PARES]


@pytest.fixture(scope="module")
def nacionales():
    # Lee cada elección una sola vez para todos los tests.
    return {fecha: votos_nacionales(fecha) for fecha in FECHAS}


# ---------------------------------------------------------------------
# Tablas de equivalencias
# ---------------------------------------------------------------------

@pytest.mark.parametrize("par", PARES, ids=IDS)
def test_tabla_sin_huecos(par):
    _, _, fecha_antes, fecha_despues, fichero = par
    eq = leer_equivalencias(CARPETA_EQUIVALENCIAS / fichero)
    columnas = ["eleccion", "cod_cand", "siglas", "grupo_a", "grupo_b", "nota"]
    assert list(eq.columns) == columnas
    assert eq.notna().all().all()
    # Cada candidatura aparece una sola vez por elección.
    assert not eq.duplicated(["eleccion", "cod_cand"]).any()
    # Solo hay filas de las dos elecciones del par.
    assert set(eq["eleccion"]) == {fecha_antes, fecha_despues}


@necesita_zips
@pytest.mark.parametrize("par", PARES, ids=IDS)
def test_tabla_coincide_con_interior(par, nacionales):
    # Cada código de la tabla existe en Interior con las mismas siglas,
    # y ninguna candidatura con el 0,1 % o más se queda fuera.
    _, _, fecha_antes, fecha_despues, fichero = par
    eq = leer_equivalencias(CARPETA_EQUIVALENCIAS / fichero)
    for fecha in [fecha_antes, fecha_despues]:
        nacional = nacionales[fecha]
        eq_fecha = eq[eq["eleccion"] == fecha]
        juntas = eq_fecha.merge(
            nacional, on="cod_cand", suffixes=("_eq", "_interior")
        )
        assert len(juntas) == len(eq_fecha)
        assert (juntas["siglas_eq"] == juntas["siglas_interior"]).all()

        pct = nacional["votos"] / nacional["votos"].sum() * 100
        grandes = nacional[pct >= 0.1]
        assert grandes["cod_cand"].isin(eq_fecha["cod_cand"]).all()


def _grupos(fichero, fecha, version):
    # {cod_cand: grupo} de una elección en una tabla.
    eq = leer_equivalencias(CARPETA_EQUIVALENCIAS / fichero)
    eq = eq[eq["eleccion"] == fecha]
    return dict(zip(eq["cod_cand"], eq["grupo_" + version]))


def test_1982_cds_nuevo_y_cd_continua_en_ap():
    # Decisión del 02/12/2026: el CDS es nuevo (sin escisión formal de
    # UCD) y CD (1979) continúa en AP-PDP (1982), en las dos versiones.
    fichero = "candidaturas_1979_1982.csv"
    for version in ["a", "b"]:
        antes = _grupos(fichero, "197903", version)
        despues = _grupos(fichero, "198210", version)
        assert despues["000015"] not in antes.values()  # CDS
        assert antes["000007"] == despues["000005"]  # CD -> AP-PDP


def test_1989_ea_escision_del_pnv():
    # Libro de códigos de Emanuele: EA (1989) es una escisión del PNV.
    # B: continúa el PNV. A: partido nuevo.
    fichero = "candidaturas_1986_1989.csv"
    assert _grupos(fichero, "198910", "b")["000074"] == "PNV"
    assert _grupos(fichero, "198910", "a")["000074"] not in (
        _grupos(fichero, "198606", "a").values()
    )


# ---------------------------------------------------------------------
# Comparación de la versión B con Emanuele
# ---------------------------------------------------------------------

# Volatilidad total de Emanuele para España (base: votos a candidaturas,
# sin blancos): conjunto 1945-2015 hasta 2011 y actualización 2015-2026
# desde 2015.
EMANUELE = {
    "1979": 12.9, "1982": 43.8, "1986": 13.2, "1989": 9.45,
    "1993": 11.45, "1996": 5.75, "2000": 8.85, "2004": 10.8,
    "2008": 5.25, "2011": 17.0, "2015": 35.5, "2016": 5.5,
    "2019A": 22.85, "2019N": 11.4, "2023": 17.1,
}

# Tolerancia fijada en docs/decisiones.md (serie histórica de H9).
TOLERANCIA = 1.5

# Excepciones: elecciones en las que la versión B se separa más de 1,5
# puntos de Emanuele por una diferencia de criterio documentada en
# docs/decisiones.md. Para cada una, el test aplica el criterio de
# Emanuele (cambios sobre la tabla, sin tocarla) y comprueba que con él
# la diferencia baja de 1,5. Así queda demostrado que el motivo es ese.
# Cada entrada: (motivo, cambios antes, cambios después, grupo residual).
EXCEPCIONES = {
    # B: 8,76. El PSP se integra en el PSOE en 1978 y este estudio suma
    # PSP-US y PSPV al PSOE (fusión), con el PSA-PA, que iba en Unidad
    # Socialista. Emanuele no hace esa suma: con PSP-US y PSPV como
    # partidos que desaparecen y el PSA-PA como nuevo, la versión B da
    # 11,69. El resto de la diferencia está en los datos de 1977 (su
    # fuente es Nohlen y Stöver, no Interior).
    "1979": (
        "PSP-US y PSPV no se suman al PSOE; PSA-PA nuevo",
        {"000080": "PSP-US", "000081": "PSPV"},
        {"000051": "PSA-PA"},
        False,
    ),
    # B: 12,97. La diferencia está en los partidos pequeños: este
    # estudio cuenta como nuevas o desaparecidas las candidaturas de
    # menos del 0,1 %; Emanuele las junta en una categoría residual.
    # Con su criterio, 12,26.
    "1993": ("candidaturas de menos del 0,1 % en un grupo residual", {}, {}, True),
    # B: 12,46. Mismo motivo que 1993. Con el grupo residual, 11,18.
    "2004": ("candidaturas de menos del 0,1 % en un grupo residual", {}, {}, True),
    # B: 32,84. Este estudio aplica la regla de fusión a las
    # confluencias: En Comú Podem, Compromís-Podemos y En Marea
    # continúan IU-LV (ICV, EUiA y EU iban en ella), Equo y Compromís-Q.
    # Emanuele compara IU-LV solo con IU-UPeC, Equo con En Comú Podem y
    # Compromís-Q con Compromís-Podemos, y trata En Marea como nueva.
    # Con su criterio, 36,16 (componentes 19,05 / 15,12 / 1,99, frente a
    # sus 19,0 / 14,85 / 1,65).
    "2015": (
        "confluencias de 2015 según Emanuele",
        {"000088": "IU", "000039": "ECP", "000012": "PODEMOS-COM"},
        {"905033": "ECP", "904850": "IU", "905008": "PODEMOS-COM",
         "905041": "EN MAREA"},
        False,
    ),
}


def _version_b(par, nacionales, cambios_antes=None, cambios_despues=None,
               resto=False):
    # Componentes de la versión B de un par, con cambios opcionales.
    _, _, fecha_antes, fecha_despues, fichero = par
    eq = leer_equivalencias(CARPETA_EQUIVALENCIAS / fichero)
    antes = dict(cambios_antes or {})
    despues = dict(cambios_despues or {})
    if resto:
        antes.update(cambios_resto(nacionales[fecha_antes], eq, fecha_antes))
        despues.update(cambios_resto(nacionales[fecha_despues], eq, fecha_despues))
    grupos_antes = votos_por_grupo(
        nacionales[fecha_antes], eq, fecha_antes, "b", antes
    )
    grupos_despues = votos_por_grupo(
        nacionales[fecha_despues], eq, fecha_despues, "b", despues
    )
    return descomponer_volatilidad(grupos_antes, grupos_despues)


# Pares que entran en la comparación (1977 no tiene serie en Emanuele).
PARES_EMANUELE = [p for p in PARES if p[1] in EMANUELE]


@necesita_zips
@pytest.mark.parametrize("par", PARES_EMANUELE, ids=[p[0] for p in PARES_EMANUELE])
def test_version_b_coincide_con_emanuele(par, nacionales):
    eleccion = par[1]
    referencia = EMANUELE[eleccion]
    if eleccion in EXCEPCIONES:
        _, cambios_antes, cambios_despues, resto = EXCEPCIONES[eleccion]
        partes = _version_b(par, nacionales, cambios_antes, cambios_despues, resto)
    else:
        partes = _version_b(par, nacionales)
    assert partes["total"] == pytest.approx(referencia, abs=TOLERANCIA)


@necesita_zips
@pytest.mark.parametrize("eleccion", sorted(EXCEPCIONES))
def test_excepciones_siguen_haciendo_falta(eleccion, nacionales):
    # Si la versión B propia ya quedara a 1,5 puntos de Emanuele, la
    # excepción sobraría y habría que quitarla.
    par = next(p for p in PARES if p[1] == eleccion)
    partes = _version_b(par, nacionales)
    assert abs(partes["total"] - EMANUELE[eleccion]) > TOLERANCIA


@necesita_zips
def test_2019_2023_igual_que_el_calculo_anterior(nacionales):
    # El par 2019N-2023 da lo mismo que datos/procesados/indices_2019_2023
    # (30,68 en A y 17,38 en B).
    par = next(p for p in PARES if p[0] == "2019N-2023")
    assert _version_b(par, nacionales)["total"] == pytest.approx(17.3793, abs=0.001)
