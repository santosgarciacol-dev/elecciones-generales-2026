"""H9. Excepcionalidad histórica: mucho salto de participación, volatilidad
no extrema.

Pre-registro (H9): el salto de participación de 2026 está entre los dos
mayores de la serie 1977-2026, y la volatilidad agregada no está entre
las tres mayores.
- La apoya: salto entre los dos mayores, y volatilidad fuera de las tres
  mayores en las dos versiones (A y B).
- La refuta: salto fuera de los dos mayores, o volatilidad entre las tres
  mayores en las dos versiones.
- No concluyente: las dos versiones de la volatilidad no coinciden.

Decisiones (docs/decisiones.md, «Serie histórica de H9…»): la serie de
participación homogénea empieza en 1986 (saltos desde 1989) y la completa
desde 1977 se informa como sensibilidad; 1977 no entra en el ranking de
volatilidad. Con los provisionales de 2026, el veredicto es provisional.

Ejecutar desde la raíz del proyecto (después de serie_participacion y
serie_historica):
    uv run python -m estudio.modelos.h9
Escribe datos/procesados/serie_historica/h9.csv.
"""

from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[3]
CARPETA = RAIZ / "datos" / "procesados" / "serie_historica"


def puesto(serie, valor):
    """Puesto de un valor en una serie ordenada de mayor a menor
    (1 = el mayor). Los empates comparten el mejor puesto."""
    # Cuántos valores son estrictamente mayores, más uno.
    return int((serie > valor).sum()) + 1


def salto_participacion(participacion, solo_homogenea):
    """Puesto del salto de 2026 entre todos los saltos de la serie.

    participacion: tabla participacion.csv. solo_homogenea: si True,
    solo los saltos entre elecciones con la misma definición (desde 1989)."""
    # Filas con salto (la primera elección no tiene anterior).
    s = participacion.dropna(subset=["salto_cer"])
    if solo_homogenea:
        s = s[s["salto_homogeneo"]]
    salto_2026 = float(s.loc[s["eleccion"] == 202611, "salto_cer"].iloc[0])
    return salto_2026, puesto(s["salto_cer"], salto_2026), len(s)


def volatilidad(vol, version):
    """Puesto de la volatilidad de 2026 en la serie de una versión.

    vol: tabla volatilidad.csv (par, eleccion, version, ..., total).
    1977 no tiene par (no tiene elección anterior): no está en la tabla."""
    # Solo las filas de la versión pedida ("a" o "b").
    v = vol[vol["version"] == version]
    total_2026 = float(v.loc[v["par"] == "2023-2026", "total"].iloc[0])
    return total_2026, puesto(v["total"], total_2026), len(v)


def veredicto(puesto_salto, puesto_a, puesto_b):
    """Regla del pre-registro."""
    # La volatilidad está «entre las tres mayores» si su puesto es 1, 2 o 3.
    alta_a, alta_b = puesto_a <= 3, puesto_b <= 3
    if alta_a != alta_b:
        return "no concluyente"
    if puesto_salto <= 2 and not alta_a:
        return "apoyada"
    return "refutada"


def contrastar():
    """Tabla con el veredicto principal (participación homogénea desde
    1986) y la sensibilidad (serie completa desde 1977)."""
    part = pd.read_csv(CARPETA / "participacion.csv")
    vol = pd.read_csv(CARPETA / "volatilidad.csv")
    va, pa, na = volatilidad(vol, "a")
    vb, pb, nb = volatilidad(vol, "b")
    filas = []
    for nombre, homogenea in [("principal: participación desde 1986", True),
                              ("sensibilidad: participación desde 1977", False)]:
        salto, ps, ns = salto_participacion(part, homogenea)
        filas.append({
            "especificacion": nombre,
            "datos_2026": "provisional (escrutinio del 99,99 %, sin CERA)",
            "salto_2026_puntos": salto, "puesto_salto": ps, "saltos_en_serie": ns,
            "volatilidad_a_2026": va, "puesto_a": pa, "elecciones_a": na,
            "volatilidad_b_2026": vb, "puesto_b": pb, "elecciones_b": nb,
            "veredicto_provisional": veredicto(ps, pa, pb),
        })
    return pd.DataFrame(filas)


def main():
    t = contrastar()
    t.to_csv(CARPETA / "h9.csv", index=False)
    print(t.T.to_string())


if __name__ == "__main__":
    main()
