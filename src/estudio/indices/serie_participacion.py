"""Serie de participación en las elecciones generales al Congreso, 1977-2026.

Para H9 (pre-registro): el salto de participación de 2026 frente al de
todas las elecciones anteriores. Definición del pre-registro:
votantes sobre el censo de residentes en España (CER), igual en toda la
serie. Decisiones: docs/decisiones.md, «Serie histórica de H9:
participación sobre el CER y tratamiento de 1977 y 1982».

- Desde 1986 el voto exterior (CERA) viene separado en el fichero 09 de
  Interior (municipio 999). CER = censo de escrutinio total menos el del
  CERA; votantes del CER = votantes totales menos los del CERA.
- En 1977, 1979 y 1982 no hay CERA separado: se usa la suma del censo y
  de los votantes de los municipios (fichero 05). Esas tres elecciones
  tienen otra definición y se marcan.
- 2026: datos provisionales de la web de Interior (sin CERA).

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.indices.serie_participacion
Escribe datos/procesados/serie_historica/participacion.csv.
Origen de los datos: Ministerio del Interior.
"""

from pathlib import Path

import pandas as pd

from estudio.leer.interior import leer_dat, leer_mesas, leer_totales_provincia

RAIZ = Path(__file__).resolve().parents[3]
CARPETA_INTERIOR = RAIZ / "datos" / "originales" / "interior"
SALIDA = RAIZ / "datos" / "procesados" / "serie_historica"

# Elecciones al Congreso con ZIP de Interior, en orden ("AAAAMM").
ELECCIONES = [
    "197706", "197903", "198210", "198606", "198910", "199306", "199603",
    "200003", "200403", "200803", "201111", "201512", "201606", "201904",
    "201911", "202307",
]
# Elecciones sin CERA separado en los ficheros: definición municipal.
SIN_CERA = {"197706", "197903", "198210"}

# Fichero 05 (datos comunes de municipios), según FICHEROS.doc: posiciones
# del documento menos 1 al principio (Python cuenta desde 0).
CAMPOS_05 = {
    "provincia":          (11, 13),   # doc. 12-13
    "municipio":          (13, 16),   # doc. 14-16
    "distrito":           (16, 18),   # doc. 17-18 (99 = total municipal)
    "censo_escrutinio":   (149, 157), # doc. 150-157
    "votos_blanco":       (189, 197), # doc. 190-197
    "votos_nulos":        (197, 205), # doc. 198-205
    "votos_candidaturas": (205, 213), # doc. 206-213
}


def _zip(eleccion):
    # Ruta del ZIP de mesas de una elección: congreso_AAAAMM/02AAAAMM_MESA.zip.
    return CARPETA_INTERIOR / f"congreso_{eleccion}" / f"02{eleccion}_MESA.zip"


def _votantes(df):
    # Votantes = votos en blanco + nulos + a candidaturas. Las columnas se
    # leen como texto: se pasan a número entero antes de sumar.
    return sum(df[c].astype(int).sum() for c in ("votos_blanco", "votos_nulos", "votos_candidaturas"))


def totales_oficiales(eleccion):
    """Censo y votantes totales (con CERA) de los 52 totales provinciales
    del fichero 07. Devuelve (censo, votantes)."""
    # leer_totales_provincia ya deja una fila por provincia (distrito 9).
    t = leer_totales_provincia(_zip(eleccion))
    # Censo de escrutinio de toda España: la suma de las 52 provincias.
    censo = int(t["censo_escrutinio"].astype(int).sum())
    return censo, int(_votantes(t))


def cera(eleccion):
    """Censo y votantes del CERA (filas de municipio 999 del fichero 09).
    Devuelve (censo, votantes); (0, 0) si la elección no los separa."""
    # Tabla de mesas con la marca es_cera (municipio 999).
    m = leer_mesas(_zip(eleccion))
    # Solo las 52 filas del CERA (una por provincia).
    c = m[m["es_cera"]]
    return int(c["censo_escrutinio"].astype(int).sum()), int(_votantes(c))


def municipios(eleccion):
    """Censo y votantes sumando los totales municipales (fichero 05,
    distrito 99). Devuelve (censo, votantes)."""
    # Todas las líneas del fichero 05, con los campos que hacen falta.
    m = leer_dat(_zip(eleccion), "05", CAMPOS_05)
    # Una fila por municipio: el total municipal lleva distrito "99".
    m = m[m["distrito"] == "99"]
    return int(m["censo_escrutinio"].astype(int).sum()), int(_votantes(m))


def fila(eleccion):
    """Una fila de la serie para una elección de Interior."""
    # Totales oficiales (CER + CERA), siempre.
    censo_total, votantes_total = totales_oficiales(eleccion)
    if eleccion in SIN_CERA:
        # 1977-1982: base municipal, otra definición (se marca).
        censo_cer, votantes_cer = municipios(eleccion)
        definicion = "municipal (sin CERA separable)"
    else:
        # Desde 1986: total menos CERA.
        censo_cera, votantes_cera = cera(eleccion)
        censo_cer = censo_total - censo_cera
        votantes_cer = votantes_total - votantes_cera
        definicion = "CER = total - CERA"
    return {
        "eleccion": eleccion,
        "definicion": definicion,
        "datos": "definitivos (Interior)",
        "censo_total": censo_total,
        "votantes_total": votantes_total,
        "participacion_total": 100 * votantes_total / censo_total,
        "censo_cer": censo_cer,
        "votantes_cer": votantes_cer,
        "participacion_cer": 100 * votantes_cer / censo_cer,
    }


def fila_2026():
    """2026 con los provisionales (sin CERA): ya calculados en
    datos/procesados/provisional_2026/nacional.csv."""
    # Lee la fila nacional que escribe estudio.indices.provisional_2026.
    n = pd.read_csv(RAIZ / "datos" / "procesados" / "provisional_2026" / "nacional.csv").iloc[0]
    return {
        "eleccion": "202611",
        "definicion": "CER (provisionales, sin CERA)",
        "datos": n["datos"],
        "censo_total": None,
        "votantes_total": None,
        "participacion_total": None,
        "censo_cer": int(n["censo_noche"]),
        "votantes_cer": int(n["votantes"]),
        "participacion_cer": float(n["participacion_cer"]),
    }


def serie():
    """Tabla con una fila por elección y el salto de participación sobre
    el CER frente a la elección anterior, en puntos."""
    # Una fila por elección de Interior, y la de 2026 al final.
    s = pd.DataFrame([fila(e) for e in ELECCIONES] + [fila_2026()])
    # Salto = participación de esta elección menos la de la anterior.
    s["salto_cer"] = s["participacion_cer"].diff()
    # El salto es homogéneo solo si las dos elecciones usan la definición
    # «total - CERA» (o la de 2026): desde 1989.
    homogenea = ~s["eleccion"].isin(SIN_CERA)
    s["salto_homogeneo"] = homogenea & homogenea.shift(1, fill_value=False)
    return s


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    s = serie()
    s.to_csv(SALIDA / "participacion.csv", index=False)
    print(s[["eleccion", "definicion", "participacion_total", "participacion_cer",
             "salto_cer", "salto_homogeneo"]].round(2).to_string(index=False))


if __name__ == "__main__":
    main()
