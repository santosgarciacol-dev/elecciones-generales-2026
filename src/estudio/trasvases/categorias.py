"""Categorías de la matriz de transferencias de votos.

Cada candidatura de una elección se asigna a una categoría (decisión
del 02/12/2026, inferencia ecológica 2019→2023):

- PP, PSOE, VOX, IZQUIERDA (izquierda del PSOE) y CS, según su grupo en
  la versión B de la tabla de equivalencias.
- TERRITORIAL: la candidatura (por su cabecera nacional) solo se
  presenta en provincias de una comunidad autónoma.
- OTROS: el resto.

Además, cada unidad territorial tiene BLANCO_NULO y ABSTENCION, que no
son candidaturas y se calculan aparte (ver agregar.py).
"""

# Grupo de la versión B de la tabla de equivalencias -> categoría.
# Las candidaturas con otro grupo (o sin fila en la tabla) pasan por la
# regla territorial y, si no la cumplen, van a OTROS.
CATEGORIA_POR_GRUPO_B = {
    "PP": "PP",
    "PSOE": "PSOE",
    "VOX": "VOX",
    "SUMAR": "IZQUIERDA",
    "CS": "CS",
}


def categorias_candidaturas(df_candidaturas, df_votos_prov, df_equivalencias,
                            eleccion):
    """Diccionario {cod_cand: categoría} para todas las candidaturas de
    una elección, también las provinciales que se suman a una cabecera.

    df_candidaturas: tabla de leer_candidaturas (fichero 03).
    df_votos_prov: tabla de leer_votos_provincia (fichero 08); da en qué
        provincias y comunidades se presenta cada candidatura.
    df_equivalencias: tabla de leer_equivalencias.
    eleccion: "201911" o "202307".
    """
    # 1. Cada candidatura a su cabecera nacional: el PSC ("000047" en
    #    2023) a la del PSOE ("000002"), etc.
    a_cabecera = dict(zip(
        df_candidaturas["cod_cand"], df_candidaturas["cabecera_nacional"]
    ))

    # 2. Grupo de la versión B de cada cabecera, según la tabla de
    #    equivalencias de esta elección.
    eq = df_equivalencias[df_equivalencias["eleccion"] == eleccion]
    grupo_b = dict(zip(eq["cod_cand"], eq["grupo_b"]))

    # 3. En cuántas comunidades autónomas se presenta cada cabecera.
    #    .map() cambia cada código provincial por su cabecera; después,
    #    groupby + nunique cuenta las comunidades distintas.
    presencia = df_votos_prov[["cod_cand", "ccaa"]].copy()
    presencia["cabecera"] = presencia["cod_cand"].map(a_cabecera)
    n_ccaa = presencia.groupby("cabecera")["ccaa"].nunique().to_dict()

    # 4. Categoría de cada cabecera.
    categoria_cabecera = {}
    for cabecera in set(a_cabecera.values()):
        grupo = grupo_b.get(cabecera)
        if grupo in CATEGORIA_POR_GRUPO_B:
            categoria_cabecera[cabecera] = CATEGORIA_POR_GRUPO_B[grupo]
        elif n_ccaa.get(cabecera, 0) == 1:
            categoria_cabecera[cabecera] = "TERRITORIAL"
        else:
            categoria_cabecera[cabecera] = "OTROS"

    # 5. Cada candidatura hereda la categoría de su cabecera.
    return {
        cod: categoria_cabecera[cabecera] for cod, cabecera in a_cabecera.items()
    }
