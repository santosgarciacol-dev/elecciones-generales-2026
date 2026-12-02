"""EXPLORATORIO: cuánto cambian los resultados del provisional al definitivo.

Compara, para julio de 2023, el escrutinio provisional de la noche
electoral (captura del Wayback Machine de la web de resultados al 100 %
de las mesas, sin voto exterior) con los resultados definitivos de
Interior (ficheros de mesa, con el voto exterior). Sirve para saber
cuánto pueden moverse las cifras provisionales de 2026 al llegar los
definitivos.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.exploratorio.provisional_definitivo_2023
Escribe datos/procesados/exploratorio/provisional_definitivo_2023.csv
y su resumen.
"""

import json
from pathlib import Path

import pandas as pd

from estudio.indices.basicos import pedersen
from estudio.indices.por_territorio import agregar_nacional
from estudio.leer.interior import leer_candidaturas, leer_votos_provincia

RAIZ = Path(__file__).resolve().parents[3]
WAYBACK = (RAIZ / "datos" / "originales" / "interior" / "congreso_202307_provisional_wayback" /
           "20230724080004_scope_data_getScopeDataTopPartidosGanadores_00000000000000000000000b_1_2_1_1_20.json")
ZIP_2023 = RAIZ / "datos" / "originales" / "interior" / "congreso_202307" / "02202307_MESA.zip"
SALIDA = RAIZ / "datos" / "procesados" / "exploratorio"


def provisional():
    """Votos y escaños provisionales por candidatura (España), de la captura."""
    e = json.loads(WAYBACK.read_text(encoding="utf-8"))["scope"]["escrutinio"]
    filas = [{"siglas": p["siglas"], "votos_pro": p["votos"]["pro"], "escanos_pro": p["cargos"]["pro"]}
             for p in e["partidos"] if p["votos"]["pro"] > 0]
    resumen = {"votantes": e["votosTotales"]["pro"], "censo": e["censoNocheEscrutado"]["pro"],
               "mesas_pct": e["porcMesasEscrutadas"]["pro"]}
    return pd.DataFrame(filas), resumen


def definitivo():
    """Votos y escaños definitivos por cabecera nacional (con CERA)."""
    n = agregar_nacional(leer_votos_provincia(ZIP_2023), leer_candidaturas(ZIP_2023))
    return n.rename(columns={"votos": "votos_def", "escanos": "escanos_def"})[["siglas", "votos_def", "escanos_def"]]


def comparar():
    pro, resumen = provisional()
    d = definitivo()
    # Las siglas de la web y las del fichero 03 no siempre coinciden; se
    # emparejan por siglas normalizadas (mayúsculas, sin puntos ni espacios).
    norm = lambda s: str(s).upper().replace(".", "").replace(" ", "")
    pro["clave"], d["clave"] = pro["siglas"].map(norm), d["siglas"].map(norm)
    t = pro.merge(d.drop(columns="siglas"), on="clave", how="outer")
    t[["votos_pro", "votos_def", "escanos_pro", "escanos_def"]] = t[["votos_pro", "votos_def", "escanos_pro", "escanos_def"]].fillna(0)
    t["pct_pro"] = 100 * t["votos_pro"] / t["votos_pro"].sum()
    t["pct_def"] = 100 * t["votos_def"] / t["votos_def"].sum()
    t["dif_puntos"] = t["pct_def"] - t["pct_pro"]
    t["dif_escanos"] = t["escanos_def"] - t["escanos_pro"]
    emparejado = 100 * t.loc[(t["votos_pro"] > 0) & (t["votos_def"] > 0), "votos_def"].sum() / t["votos_def"].sum()
    s = {
        "votos_candidaturas_pro": int(t["votos_pro"].sum()),
        "votos_candidaturas_def": int(t["votos_def"].sum()),
        "aumento_votos_pct": 100 * (t["votos_def"].sum() / t["votos_pro"].sum() - 1),
        # «Volatilidad» entre provisional y definitivo: lo que se mueven
        # los porcentajes (Pedersen entre las dos versiones).
        "pedersen_pro_def": pedersen(dict(zip(t["clave"], t["votos_pro"])), dict(zip(t["clave"], t["votos_def"]))),
        "max_dif_puntos": t["dif_puntos"].abs().max(),
        "escanos_que_cambian": int(t["dif_escanos"].abs().sum() / 2),
        "pct_voto_definitivo_emparejado": emparejado,
        "mesas_provisional_pct": resumen["mesas_pct"],
    }
    return t.sort_values("votos_def", ascending=False), pd.DataFrame([s])


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    t, s = comparar()
    t.to_csv(SALIDA / "provisional_definitivo_2023.csv", index=False)
    s.to_csv(SALIDA / "provisional_definitivo_2023_resumen.csv", index=False)
    print(s.T.round(3).to_string())
    print(t.head(10)[["siglas", "pct_pro", "pct_def", "dif_puntos", "escanos_pro", "escanos_def"]].round(3).to_string(index=False))


if __name__ == "__main__":
    main()
