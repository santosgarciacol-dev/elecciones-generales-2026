"""H7b. ¿Presentarse en más candidaturas reduce los escaños de la izquierda?

Pre-registro (H7b): simulación D'Hondt por provincia, con la barrera del
3 %, sumando los votos de 2026 de las candidaturas que en 2023 iban
dentro de Sumar. Se apoya si la izquierda obtiene al menos un escaño más
con las candidaturas agrupadas; se refuta si no hay ningún escaño de
diferencia. Es determinista y no lleva intervalo. Supone que todos los
votos se habrían sumado, y el informe lo dice como límite.

Con los datos PROVISIONALES de 2026, el veredicto es provisional (regla
de provisionales y definitivos, docs/decisiones.md).

Ejecutar desde la raíz del proyecto (después de
estudio.indices.provisional_2026):
    uv run python -m estudio.modelos.h7b
Escribe datos/procesados/provisional_2026/h7b_provincias.csv y h7b_resumen.csv.
"""

from pathlib import Path

import pandas as pd

from estudio.escanos.dhondt import repartir_dhondt

RAIZ = Path(__file__).resolve().parents[3]
CARPETA = RAIZ / "datos" / "procesados" / "provisional_2026"

# Candidaturas de 2026 (agrupaciones de la web) que en 2023 iban dentro
# de Sumar: datos/equivalencias/candidaturas_2023_2026.csv (decisión del
# 02/12/2026). Frente Amplio, Podemos, Compromís-Front Valencià, Unidad
# del Pueblo Canario y Drago Canarias.
SUMAR_2023 = ["13", "12", "77", "30", "27"]

# Grupo «izquierda» de H7, fijado en el pre-registro: PSOE, Sumar,
# Podemos y los demás partidos de la coalición Sumar de 2023, ERC,
# EH Bildu, BNG, Compromís, Adelante Andalucía y CUP (la CUP no se
# presenta en 2026).
IZQUIERDA = ["1", *SUMAR_2023, "43", "133", "109", "4"]
AGRUPADA = "SUMAR_2023_AGRUPADA"

# Unidad del Pueblo Canario (agrupación 30) incluye a Nueva Canarias,
# que en 2023 se presentó sola y no iba en Sumar. Variantes del perímetro
# (docs/desviaciones.md, 02/12/2026):
#   "entera":     UPC se suma entera a la candidatura agrupada.
#   "sin_upc":    UPC no se suma: el perímetro es estrictamente el de los
#                 partidos de Sumar 2023 que se presentan por separado.
#   "menos_nc":   a UPC se le restan los votos de NC-bc en 2023 en esa
#                 provincia (como mínimo, 0); ese resto se suma y los
#                 votos de NC se quedan en una candidatura aparte.
UPC = "30"
NC = "NC_2023"
VOTOS_NC_2023 = {"35": 42430, "38": 3165}  # fichero 08 de 2023, cód. 000032
VARIANTES = ["entera", "sin_upc", "menos_nc"]


def simular(largas, variante="entera"):
    """Escaños por provincia con las candidaturas separadas (los votos
    provisionales tal cual) y agrupadas (sumando las de SUMAR_2023).

    largas: tabla candidaturas_provincias.csv (provincia, agrupacion,
    votos, escanos, votos_blanco).
    variante: tratamiento de UPC (ver VARIANTES).
    """
    filas = []
    for provincia, d in largas.groupby("provincia"):
        escanos = int(d["escanos"].sum())
        blanco = int(d["votos_blanco"].iloc[0])
        separadas = repartir_dhondt(dict(zip(d["agrupacion"], d["votos"])), escanos, blanco)

        # Agrupadas: las candidaturas de Sumar 2023 pasan a ser una sola.
        votos_agr = {}
        for a, v in zip(d["agrupacion"], d["votos"]):
            if a == UPC and variante == "sin_upc":
                clave = a
            elif a == UPC and variante == "menos_nc":
                # La parte de NC se queda aparte; el resto se agrupa.
                parte_nc = min(v, VOTOS_NC_2023.get(provincia, 0))
                votos_agr[NC] = votos_agr.get(NC, 0) + parte_nc
                v = v - parte_nc
                clave = AGRUPADA
            else:
                clave = AGRUPADA if a in SUMAR_2023 else a
            votos_agr[clave] = votos_agr.get(clave, 0) + v
        agrupadas = repartir_dhondt(votos_agr, escanos, blanco)

        izq_sep = sum(n for a, n in separadas.items() if a in IZQUIERDA)
        # NC no está en el grupo «izquierda» del pre-registro: sus escaños
        # no cuentan en ninguna de las dos simulaciones.
        izq_agr = sum(n for a, n in agrupadas.items() if a in IZQUIERDA or a == AGRUPADA)
        filas.append({
            "variante": variante,
            "provincia": provincia,
            "escanos": escanos,
            "sumar2023_separadas": sum(separadas.get(a, 0) for a in SUMAR_2023),
            "sumar2023_agrupadas": agrupadas.get(AGRUPADA, 0),
            "izquierda_separadas": izq_sep,
            "izquierda_agrupadas": izq_agr,
            "diferencia_izquierda": izq_agr - izq_sep,
        })
    return pd.DataFrame(filas)


def veredicto(diferencia_total):
    """Apoyada con al menos un escaño más; refutada con ninguno."""
    if diferencia_total >= 1:
        return "apoyada"
    if diferencia_total == 0:
        return "refutada"
    return "no concluyente"


def veredicto_robusto(veredictos):
    """El veredicto solo cuenta si las tres variantes de UPC coinciden;
    si no, «no concluyente» (desviaciones.md, 02/12/2026)."""
    return veredictos[0] if len(set(veredictos)) == 1 else "no concluyente"


def main():
    largas = pd.read_csv(CARPETA / "candidaturas_provincias.csv",
                         dtype={"provincia": str, "agrupacion": str})
    tablas, filas = [], []
    for variante in VARIANTES:
        p = simular(largas, variante)
        total = int(p["diferencia_izquierda"].sum())
        tablas.append(p)
        filas.append({
            "variante": variante,
            "datos": "provisional (escrutinio del 99,99 %, sin CERA; descarga del 02/12/2026)",
            "izquierda_separadas": int(p["izquierda_separadas"].sum()),
            "izquierda_agrupadas": int(p["izquierda_agrupadas"].sum()),
            "diferencia": total,
            "sumar2023_separadas": int(p["sumar2023_separadas"].sum()),
            "sumar2023_agrupadas": int(p["sumar2023_agrupadas"].sum()),
            "provincias_con_cambio": int((p["diferencia_izquierda"] != 0).sum()),
            "veredicto_variante": veredicto(total),
        })
    resumen = pd.DataFrame(filas)
    resumen["veredicto_provisional"] = veredicto_robusto(resumen["veredicto_variante"].tolist())
    p = pd.concat(tablas, ignore_index=True)
    p.to_csv(CARPETA / "h7b_provincias.csv", index=False)
    resumen.to_csv(CARPETA / "h7b_resumen.csv", index=False)
    print(resumen.to_string())
    print(p[p["diferencia_izquierda"] != 0].to_string())


if __name__ == "__main__":
    main()
