"""H1, fuente encuesta: de dónde sale la ganancia neta de Vox (3584).

Pre-registro, H1: proporción del aumento neto de votos de Vox entre 2023
y 2026 que procede de personas que no votaron en 2023. Fuente 2:
preelectoral del CIS 3584, recuerdo de voto de 2023 cruzado con
intención de voto en 2026. Variables y reglas: docs/decisiones.md,
«H1, fuente encuesta: variables del 3584, fijadas antes de cruzarlas».

Esta fuente sola no decide el veredicto (el pre-registro exige dos).

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.modelos.h1_cis
Escribe datos/procesados/h1/fuente_3584.csv.
Origen de los datos: Centro de Investigaciones Sociológicas.
"""

from pathlib import Path

import numpy as np
import pandas as pd

from estudio.leer.cis import leer_3584

RAIZ = Path(__file__).resolve().parents[3]
ZIP_3584 = RAIZ / "datos" / "originales" / "cis" / "3584" / "MD3584.zip"
SALIDA = RAIZ / "datos" / "procesados" / "h1"

# Semilla y réplicas del bootstrap: las mismas que en H10 (regla 2.5).
SEMILLA = 20261129
REPLICAS = 1000

# Códigos del CIS que se usan.
VOX = 3
NO_VOTO_2023 = {9997, 9995}  # «no votó» y «no tenía edad» (altas del censo)
NO_VOTARIA_2026 = 9997       # «no votaría»
# Respuestas que quedan fuera (decisión, punto 2).
FUERA_RECUERDO = {9996, 9998, 9999}            # sin derecho, no recuerda, N.C.
FUERA_INTENCION = {8993, 8994, 9998, 9999}     # izquierda/derecha genérica, no sabe, N.C.


def preparar(df):
    """Filtra las respuestas válidas y crea las categorías de origen y
    destino: "vox", "no_voto" y "otro"."""
    # Se quitan las respuestas que no cuentan (decisión, punto 2).
    v = df[~df["recuerdo"].isin(FUERA_RECUERDO) & ~df["intencion"].isin(FUERA_INTENCION)].copy()
    # Origen en 2023: Vox, no votante (incluye a quien no tenía edad) u otro.
    v["origen"] = np.where(v["recuerdo"] == VOX, "vox",
                           np.where(v["recuerdo"].isin(NO_VOTO_2023), "no_voto", "otro"))
    # Destino en 2026: Vox, no votaría u otro.
    v["destino"] = np.where(v["intencion"] == VOX, "vox",
                            np.where(v["intencion"] == NO_VOTARIA_2026, "no_voto", "otro"))
    return v


def proporcion(v):
    """Proporción de la ganancia neta de Vox que viene de la no votación,
    con las proporciones ponderadas por PESO. Devuelve un diccionario con
    la proporción y sus piezas (en tanto por uno de la muestra válida)."""
    # Peso total de la muestra válida (el denominador de todos los %).
    total = v["peso"].sum()

    def p(mascara):
        # Proporción ponderada de las entrevistas que cumplen la máscara.
        return v.loc[mascara, "peso"].sum() / total

    # Entradas: no votantes de 2023 que votarían a Vox en 2026.
    entra = p((v["origen"] == "no_voto") & (v["destino"] == "vox"))
    # Salidas: votantes de Vox en 2023 que no votarían en 2026.
    sale = p((v["origen"] == "vox") & (v["destino"] == "no_voto"))
    # Cambio neto de Vox en la muestra: % 2026 menos % 2023.
    cambio = p(v["destino"] == "vox") - p(v["origen"] == "vox")
    ganancia = entra - sale
    return {
        "entrada_desde_no_voto": entra,
        "salida_a_no_voto": sale,
        "ganancia_neta_no_voto": ganancia,
        "cambio_neto_vox": cambio,
        # Si el cambio neto fuera 0, la proporción no está definida.
        "proporcion": ganancia / cambio if cambio != 0 else float("nan"),
    }


def bootstrap(v, replicas=REPLICAS, semilla=SEMILLA):
    """Proporciones de las réplicas: remuestreo con reemplazo dentro de
    cada provincia, conservando su número de entrevistas (regla de H10)."""
    # Generador de números aleatorios con la semilla fija.
    rng = np.random.default_rng(semilla)
    # Posiciones de las entrevistas de cada provincia.
    grupos = [g.index.to_numpy() for _, g in v.groupby("provincia")]
    resultados = []
    for _ in range(replicas):
        # En cada provincia se sacan tantas entrevistas como tiene, con
        # reemplazo, y se juntan todas.
        idx = np.concatenate([rng.choice(g, size=len(g), replace=True) for g in grupos])
        resultados.append(proporcion(v.loc[idx])["proporcion"])
    return np.array(resultados)


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    v = preparar(leer_3584(ZIP_3584)).reset_index(drop=True)
    r = proporcion(v)
    reps = bootstrap(v)
    # Percentiles 2,5 y 97,5 de las réplicas (sin las no definidas).
    inf, sup = np.nanpercentile(reps, [2.5, 97.5])
    fila = {**r, "ic_inf": inf, "ic_sup": sup, "entrevistas_validas": len(v),
            "nota": "fuente 2 de H1 (3584, intención de voto); no decide el veredicto sola"}
    pd.DataFrame([fila]).to_csv(SALIDA / "fuente_3584.csv", index=False)
    print(pd.Series(fila).to_string())


if __name__ == "__main__":
    main()
