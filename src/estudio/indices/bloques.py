"""Volatilidad entre bloques y saliencia de la división izquierda-derecha.

EXPLORATORIO (no pre-registrado como contraste; usa los grupos de H7).

- Volatilidad entre bloques (Bartolini y Mair, 1990): cambio neto del
  porcentaje de cada bloque, la mitad de la suma de los cambios en valor
  absoluto. Es la parte de la volatilidad total que cruza de un bloque a
  otro; el resto es volatilidad dentro de los bloques.
- Saliencia de la división = volatilidad entre bloques / volatilidad
  total (Emanuele, Marino y Angelucci, 2020, IPSR 50(3), p. 328).

Bloques: los de H7 del pre-registro. Izquierda: PSOE, Sumar, Podemos y
los demás partidos de la coalición Sumar de 2023, ERC, EH Bildu, BNG,
Compromís, Adelante Andalucía y CUP. Derecha: PP, Vox, SALF y UPN.
«Ni uno ni otro»: el resto. Para 2019, que el pre-registro no cubre: los
antecesores de Sumar (Unidas Podemos, En Comú Podem, En Común-UP, Más
País, Més Compromís) a la izquierda; Cs y Navarra Suma a la derecha
(variante de sensibilidad: Cs en «ni uno ni otro»).

Base: votos a candidaturas (sin blancos), como el resto de índices.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.indices.bloques
Escribe datos/procesados/bloques/nacional.csv y provincias.csv.
"""

from pathlib import Path

import pandas as pd

from estudio.leer.interior import leer_candidaturas, leer_votos_provincia

RAIZ = Path(__file__).resolve().parents[3]
INTERIOR = RAIZ / "datos" / "originales" / "interior"
PROVISIONAL = RAIZ / "datos" / "procesados" / "provisional_2026" / "candidaturas_provincias.csv"
VOLATILIDAD = RAIZ / "datos" / "procesados" / "serie_historica" / "volatilidad.csv"
SALIDA = RAIZ / "datos" / "procesados" / "bloques"

# Siglas de la cabecera nacional (fichero 03) de cada bloque, por elección.
IZQUIERDA = {
    "201911": {"PSOE", "PODEMOS-IU", "ECP-GUANYEM", "PODEMOS-EU", "MÁS PAÍS-EQ", "MÁS PAÍS",
               "MÉS COMPROM", "M PAÍS-CHA-", "ERC-SOBIRANISTES", "EH Bildu", "BNG", "CUP-PR"},
    "202307": {"PSOE", "SUMAR", "ERC", "EH Bildu", "B.N.G.", "CUP-PR", "ADELANTE ANDALUCÍA"},
}
DERECHA = {
    "201911": {"PP", "VOX", "Cs", "NA+"},
    "202307": {"PP", "VOX", "U.P.N."},
}
# 2026: agrupaciones de la web de Interior (las mismas que en h7b.py).
IZQUIERDA_2026 = {"1", "13", "12", "77", "30", "27", "43", "133", "109", "4"}
DERECHA_2026 = {"7", "6", "3", "67"}


def bloque(sigla, eleccion, cs_derecha=True):
    """Bloque de una candidatura: "izquierda", "derecha" o "otros"."""
    # Variante de sensibilidad: Cs fuera de los bloques.
    if sigla == "Cs" and not cs_derecha:
        return "otros"
    if sigla in IZQUIERDA[eleccion]:
        return "izquierda"
    if sigla in DERECHA[eleccion]:
        return "derecha"
    return "otros"


def votos_interior(eleccion, cs_derecha=True):
    """Votos por provincia y bloque de una elección de Interior (2019, 2023)."""
    z = INTERIOR / f"congreso_{eleccion}" / f"02{eleccion}_MESA.zip"
    c = leer_candidaturas(z)
    v = leer_votos_provincia(z)
    # Cada candidatura provincial a su cabecera nacional, y de ahí a las siglas.
    cab = dict(zip(c["cod_cand"], c["cabecera_nacional"]))
    sig = dict(zip(c["cod_cand"], c["siglas"]))
    v["siglas_cabecera"] = v["cod_cand"].map(cab).map(sig)
    v["bloque"] = [bloque(s, eleccion, cs_derecha) for s in v["siglas_cabecera"]]
    return v.groupby(["provincia", "bloque"], as_index=False)["votos"].sum()


def votos_2026():
    """Votos por provincia y bloque en 2026 (provisionales)."""
    d = pd.read_csv(PROVISIONAL, dtype={"provincia": str, "agrupacion": str})
    d["bloque"] = ["izquierda" if a in IZQUIERDA_2026 else "derecha" if a in DERECHA_2026 else "otros"
                   for a in d["agrupacion"]]
    return d.groupby(["provincia", "bloque"], as_index=False)["votos"].sum()


def porcentajes(v):
    """Tabla ámbito x bloque con el porcentaje de cada bloque."""
    t = v.pivot_table(index="provincia", columns="bloque", values="votos", aggfunc="sum", fill_value=0)
    # Fila «nacional»: suma de las provincias.
    t.loc["nacional"] = t.sum()
    for b in ["izquierda", "derecha", "otros"]:
        if b not in t.columns:
            t[b] = 0
    return 100 * t[["izquierda", "derecha", "otros"]].div(t.sum(axis=1), axis=0)


def volatilidad_bloques(antes, despues):
    """Volatilidad entre bloques por ámbito: la mitad de la suma de los
    cambios de porcentaje de los tres bloques, en valor absoluto."""
    return (despues - antes).abs().sum(axis=1) / 2


def calcular(cs_derecha=True):
    """Tablas nacional y provincial para 2019N→2023 y 2023→2026."""
    p19 = porcentajes(votos_interior("201911", cs_derecha))
    p23 = porcentajes(votos_interior("202307"))
    p26 = porcentajes(votos_2026())
    vol = pd.read_csv(VOLATILIDAD)
    total_b = dict(zip(vol.loc[vol["version"] == "b", "par"], vol.loc[vol["version"] == "b", "total"]))
    filas, provincias = [], []
    for par, a, b, etiqueta in [("2019N-2023", p19, p23, "definitivos"),
                                ("2023-2026", p23, p26, "2026 provisional")]:
        bv = volatilidad_bloques(a, b)
        tv = total_b[par]
        filas.append({
            "par": par, "datos": etiqueta, "cs_en_derecha": cs_derecha,
            "izquierda_antes": a.loc["nacional", "izquierda"], "izquierda_despues": b.loc["nacional", "izquierda"],
            "derecha_antes": a.loc["nacional", "derecha"], "derecha_despues": b.loc["nacional", "derecha"],
            "volatilidad_total_b": tv, "volatilidad_entre_bloques": bv["nacional"],
            "volatilidad_dentro_bloques": tv - bv["nacional"], "saliencia": bv["nacional"] / tv,
        })
        provincias.append(pd.DataFrame({"par": par, "provincia": bv.index, "volatilidad_entre_bloques": bv.values,
                                        "izquierda_antes": a["izquierda"].values,
                                        "izquierda_despues": b.reindex(a.index)["izquierda"].values}))
    return pd.DataFrame(filas), pd.concat(provincias, ignore_index=True)


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    nac, prov = calcular(cs_derecha=True)
    sens, _ = calcular(cs_derecha=False)
    nac = pd.concat([nac, sens[sens["par"] == "2019N-2023"]], ignore_index=True)
    nac.to_csv(SALIDA / "nacional.csv", index=False)
    prov[prov["provincia"] != "nacional"].to_csv(SALIDA / "provincias.csv", index=False)
    print(nac.round(2).to_string(index=False))


if __name__ == "__main__":
    main()
