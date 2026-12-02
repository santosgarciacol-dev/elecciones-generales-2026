"""Genera las secciones de resultados del informe a partir de los ficheros
de datos/procesados/. Ninguna cifra del informe se escribe a mano.

Ejecutar desde la raíz del proyecto (después de los programas que
calculan los resultados; ver estudio.reproducir):
    uv run python -m estudio.informe.generar

Escribe en informe/generado/:
- linea_base.md: índices de 2019 y 2023 (capítulo 4, «El 29-N en cifras»);
- h10.md: ficha de resultados de H10 (capítulo 5);
- validacion_trasvases.md: validación de la inferencia ecológica con
  2019→2023 (capítulo 3, paso previo pre-registrado);
- reproducibilidad.md: qué programa genera cada tabla (anexo).

Las tablas llevan la marca «Tabla @»; estudio.informe.montar las numera
al montar el documento completo.
"""

from pathlib import Path

import pandas as pd

from estudio.informe.formato import (
    intervalo, numero, porcentaje, puntos, tabla_markdown,
)

RAIZ = Path(__file__).resolve().parents[3]
PROCESADOS = RAIZ / "datos" / "procesados"
SALIDA = RAIZ / "informe" / "generado"

FUENTE_INTERIOR = "Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados de noviembre de 2019 y julio de 2023)."
FUENTE_CIS_3584 = "Fuente: elaboración propia a partir del estudio 3584 del Centro de Investigaciones Sociológicas (preelectoral de las elecciones generales de 2026)."
FUENTE_TRASVASES = "Fuente: elaboración propia a partir de datos del Ministerio del Interior (resultados por mesa de noviembre de 2019 y julio de 2023) y del estudio 3420 del Centro de Investigaciones Sociológicas (actualización del 07-11-2023)."

ETIQUETAS = {
    "PP": "PP", "PSOE": "PSOE", "VOX": "Vox", "IZQUIERDA": "Izquierda del PSOE",
    "CS": "Cs", "TERRITORIAL": "Ámbito territorial", "OTROS": "Otros",
    "BLANCO_NULO": "Blanco y nulo", "ABSTENCION": "Abstención",
    "NET_ENTRIES": "Nuevos electores", "NET_EXITS": "Bajas del censo",
}
ORDEN_ORIGEN = ["PP", "PSOE", "VOX", "IZQUIERDA", "CS", "TERRITORIAL", "OTROS",
                "BLANCO_NULO", "ABSTENCION", "NET_ENTRIES"]
ORDEN_DESTINO = ["PP", "PSOE", "VOX", "IZQUIERDA", "TERRITORIAL", "OTROS",
                 "BLANCO_NULO", "ABSTENCION"]
NOMBRE_ELECCION = {"201911": "Noviembre de 2019", "202307": "Julio de 2023"}


# ---------------------------------------------------------------------
# Línea de base 2019-2023
# ---------------------------------------------------------------------

def linea_base():
    carpeta = PROCESADOS / "indices_2019_2023"
    nac = pd.read_csv(carpeta / "nacional.csv", dtype={"eleccion": str}).set_index("eleccion")
    vol = pd.read_csv(carpeta / "volatilidad.csv").set_index("version")

    filas = []
    for e in ["201911", "202307"]:
        r = nac.loc[e]
        filas.append([
            NOMBRE_ELECCION[e],
            f"{numero(r['participacion_cer'])} %",
            f"{numero(r['participacion_con_cera'])} %",
            numero(r["nep_votos"], 2), numero(r["nep_escanos"], 2),
            numero(r["gallagher"], 2),
        ])
    t1 = tabla_markdown(
        ["Elección", "Participación sobre el CER", "Participación con CERA",
         "Número efectivo (votos)", "Número efectivo (escaños)", "Índice de Gallagher"],
        filas,
    )

    nombres = {"a": "Versión A (estricta)", "b": "Versión B (continuación)",
               "b_criterio_emanuele": "Versión B con el criterio de Emanuele"}
    filas_v = []
    for v in ["a", "b", "b_criterio_emanuele"]:
        r = vol.loc[v]
        filas_v.append([nombres[v], numero(r["regeneracion"], 2), numero(r["alteracion"], 2),
                        numero(r["otros"], 2), numero(r["total"], 2)])
    filas_v.append(["Emanuele (actualización 2015-2026)", "3,75", "12,30", "1,05", "17,10"])
    t2 = tabla_markdown(["", "Regeneración", "Alteración", "Otros", "Total"], filas_v)

    a, b = nac.loc["201911"], nac.loc["202307"]
    texto = f"""## Línea de base: noviembre de 2019 y julio de 2023

La participación sobre el censo de residentes en España (CER) pasa del {numero(a['participacion_cer'])} % en noviembre de 2019 al {numero(b['participacion_cer'])} % en julio de 2023 (Tabla @). Con el voto exterior (CERA) incluido, las cifras oficiales son {numero(a['participacion_con_cera'])} % y {numero(b['participacion_con_cera'])} %: el CERA vota en una proporción mucho menor y reduce la participación total. Por eso el estudio usa una sola definición, sobre el CER, en toda la serie.

El número efectivo de partidos según los votos disminuye de {numero(a['nep_votos'], 2)} a {numero(b['nep_votos'], 2)}, y según los escaños, de {numero(a['nep_escanos'], 2)} a {numero(b['nep_escanos'], 2)}. El índice de desproporcionalidad de Gallagher pasa de {numero(a['gallagher'], 2)} a {numero(b['gallagher'], 2)}. Las cifras de 2019 coinciden con las publicadas por Gallagher (6,36; 6,07 y 4,68).

**Tabla @**
*Participación, fragmentación y desproporcionalidad. España, noviembre de 2019 y julio de 2023*

{t1}

{FUENTE_INTERIOR} Número efectivo de partidos: Laakso y Taagepera (1979). Índice de Gallagher (1991). Porcentajes del número efectivo y de Gallagher sobre los votos a candidaturas; PSOE y PSC, y el resto de candidaturas con la misma cabecera nacional, se suman.

La volatilidad de Pedersen entre las dos elecciones es de {numero(vol.loc['a', 'total'], 2)} puntos en la versión A, que trata las coaliciones nuevas como partidos nuevos, y de {numero(vol.loc['b', 'total'], 2)} en la versión B, que trata fusiones y escisiones como continuación (Tabla @). La regeneración, que recoge las candidaturas que entran o salen del sistema, es de {numero(vol.loc['a', 'regeneracion'], 2)} en la versión A y de {numero(vol.loc['b', 'regeneracion'], 2)} en la B: en la A, SUMAR cuenta como candidatura nueva y sus antecesoras de 2019, como salidas. Con el criterio de Emanuele en las tres candidaturas en que difiere del de este estudio, la regeneración ({numero(vol.loc['b_criterio_emanuele', 'regeneracion'], 2)}) y la alteración ({numero(vol.loc['b_criterio_emanuele', 'alteracion'], 2)}) coinciden con las de su serie; la diferencia del total está en los partidos con menos del 1 % de los votos.

**Tabla @**
*Volatilidad de Pedersen y sus componentes. Noviembre de 2019 a julio de 2023*

{t2}

{FUENTE_INTERIOR} Componentes según Chiaramonte y Emanuele (2017), con su umbral del 1 % del voto nacional. Serie de Emanuele: actualización 2015-2026 de su base de datos (Emanuele, 2015). Tabla de equivalencias: `datos/equivalencias/candidaturas_2019_2023.csv`.

El Gráfico @ muestra el cambio de cada grupo de candidaturas en la versión B.

**Gráfico @**
*Cambio del porcentaje de voto por grupo de candidaturas (versión B), de noviembre de 2019 a julio de 2023*

![Cambio del porcentaje de voto por grupo](../figuras/cambio_partidos_2019_2023.png)

{FUENTE_INTERIOR} Grupos con un cambio de al menos 0,5 puntos. SUMAR se compara con la suma de sus antecesoras de 2019.

La desproporcionalidad es mayor en las provincias con menos escaños (Gráfico @): con un solo escaño, Ceuta y Melilla son los casos extremos.

**Gráfico @**
*Índice de Gallagher por provincia según sus escaños, julio de 2023*

![Índice de Gallagher por provincia](../figuras/gallagher_provincias_2023.png)

{FUENTE_INTERIOR}
"""
    return texto


# ---------------------------------------------------------------------
# H10
# ---------------------------------------------------------------------

def _frase_sensibilidad(r, nombres):
    """Frase con las especificaciones cuyo veredicto difiere del principal."""
    principal = r.loc["principal", "veredicto"]
    distintas = [f"{nombres[e].lower()} ({r.loc[e, 'veredicto']})"
                 for e in nombres if e != "principal" and r.loc[e, "veredicto"] != principal]
    if not distintas:
        return "El veredicto es el mismo en todas."
    return ("El veredicto cambia en: " + "; ".join(distintas)
            + ". En el resto se mantiene.")


def _max_dif_wald(r):
    """Mayor diferencia absoluta entre los límites de Wald y de bootstrap."""
    return max((r["ic_wald_inf"] - r["ic_bootstrap_inf"]).abs().max(),
               (r["ic_wald_sup"] - r["ic_bootstrap_sup"]).abs().max())


def h10():
    r = pd.read_csv(PROCESADOS / "h10" / "resultados.csv").set_index("especificacion")
    p = r.loc["principal"]
    filas = [
        ["18 a 29 años", porcentaje(p["disponibles_jovenes"]), porcentaje(p["cruza_jovenes"]),
         numero(p["n_disponibles_jovenes"], 0)],
        ["45 años o más", porcentaje(p["disponibles_mayores"]), porcentaje(p["cruza_mayores"]),
         numero(p["n_disponibles_mayores"], 0)],
    ]
    t1 = tabla_markdown(
        ["Grupo de edad", "Disponibles (sobre válidos)", "Cruzan de bloque (sobre disponibles)",
         "Disponibles (n sin ponderar)"],
        filas,
    )
    nombres = {
        "principal": "Principal (nota de 7 o más; 18-29 frente a 45 o más)",
        "corte 6": "Nota de 6 o más",
        "corte 8": "Nota de 8 o más",
        "con regionales": "Con los partidos de ámbito territorial",
        "18-29 frente a 30 o más": "18-29 frente a 30 o más",
    }
    filas_s = []
    for esp, nombre in nombres.items():
        x = r.loc[esp]
        filas_s.append([
            nombre, puntos(x["diferencia"]),
            intervalo(x["ic_bootstrap_inf"], x["ic_bootstrap_sup"]),
            intervalo(x["ic_wald_inf"], x["ic_wald_sup"]),
            x["veredicto"],
        ])
    t2 = tabla_markdown(
        ["Especificación", "Diferencia (puntos)", "IC 95 % bootstrap", "IC 95 % Wald (ampliación)",
         "Veredicto según la regla"],
        filas_s,
    )
    texto = f"""## H10. Disponibilidad electoral de los jóvenes

**Enunciado.** Entre los votantes que consideran más de un partido, los de 18 a 29 años consideran partidos de bloques distintos en mayor proporción que los de 45 años o más.

**Regla pre-registrada.** Se apoya si la diferencia es de al menos 5 puntos con el intervalo al 95 % entero por encima de 0; se refuta si el límite superior del intervalo queda por debajo de 5 puntos; en otro caso, no concluyente.

**Datos y nivel.** Individual. Estudio 3584 del CIS, pregunta P6 (probabilidad de 0 a 10 de votar a PP, PSOE, Vox, Frente Amplio, Podemos y Se Acabó La Fiesta), con el peso `PESO`. Considerar un partido es darle 7 o más; disponible es considerar dos o más; cruzar de bloque es considerar al menos uno de izquierda (PSOE, Frente Amplio, Podemos) y uno de derecha (PP, Vox, Se Acabó La Fiesta). Intervalo por bootstrap con 1.000 réplicas remuestreando dentro de cada provincia.

**Resultado.** Entre los disponibles, cruza de bloque el {porcentaje(p['cruza_jovenes'])} de los de 18 a 29 años y el {porcentaje(p['cruza_mayores'])} de los de 45 o más (Tabla @). La diferencia es de {puntos(p['diferencia'])} puntos, con un intervalo al 95 % de {intervalo(p['ic_bootstrap_inf'], p['ic_bootstrap_sup'])}. La diferencia es positiva y su intervalo excluye el 0, pero el límite superior queda por debajo de los 5 puntos que exige la regla.

**Tabla @**
*Disponibilidad y cruce de bloque por grupo de edad*

{t1}

{FUENTE_CIS_3584} Porcentajes ponderados con `PESO`.

**Veredicto: {p['veredicto']}.**

**Sensibilidad.** Las comprobaciones previstas en el pre-registro se recogen en la Tabla @. {_frase_sensibilidad(r, nombres)} La mayor diferencia entre los límites del intervalo de Wald (ampliación, con el tamaño efectivo de Kish) y los del bootstrap es de {numero(_max_dif_wald(r) * 100)} puntos.

**Tabla @**
*H10: diferencia entre grupos de edad y comprobaciones de sensibilidad*

{t2}

{FUENTE_CIS_3584} Diferencia: porcentaje que cruza de bloque entre los disponibles de 18 a 29 años menos el de los mayores.

**Gráfico @**
*H10: diferencia entre grupos de edad con su intervalo al 95 % (bootstrap)*

![H10: diferencia con intervalo](../figuras/h10_intervalos.png)

{FUENTE_CIS_3584} La línea discontinua marca el umbral de 5 puntos de la regla pre-registrada.

**Lectura.** Entre quienes consideran más de un partido, la gran mayoría lo hace dentro de un mismo bloque, en todas las edades. El nivel de disponibilidad, que no decide el veredicto, es parecido en los dos grupos ({porcentaje(p['disponibles_jovenes'])} y {porcentaje(p['disponibles_mayores'])}). Según el propio pre-registro, refutar H10 es compatible con el realineamiento, pero no lo demuestra. Origen de los datos: Centro de Investigaciones Sociológicas.
"""
    return texto


# ---------------------------------------------------------------------
# Validación de la inferencia ecológica 2019-2023
# ---------------------------------------------------------------------

def _matriz(prop, filas, columnas):
    """Tabla en porcentaje con un decimal (filas: origen; columnas: destino)."""
    filas = [f for f in filas if f in prop.index]
    columnas = [c for c in columnas if c in prop.columns]
    cuerpo = []
    for f in filas:
        cuerpo.append([ETIQUETAS[f]] + [numero(prop.loc[f, c] * 100) for c in columnas])
    return tabla_markdown(["2019 \\ 2023"] + [ETIQUETAS[c] for c in columnas], cuerpo)


def validacion_trasvases():
    carpeta = PROCESADOS / "trasvases_2019_2023"
    lp = pd.read_csv(carpeta / "lphom_umbral20_proporciones.csv", index_col=0)
    cis = pd.read_csv(carpeta / "cis_proporciones.csv", index_col=0)
    n_cis = pd.read_csv(carpeta / "cis_entrevistas.csv", index_col=0)["entrevistas"]
    dif = pd.read_csv(carpeta / "diferencias_umbral20.csv", index_col=0)
    resumen = pd.read_csv(carpeta / "resumen.csv")
    prov = pd.read_csv(carpeta / "lphom_umbral20_provincias.csv", dtype={"provincia": str})
    r20 = resumen[resumen["umbral"] == 0.2].iloc[0]
    r10 = resumen[resumen["umbral"] == 0.1].iloc[0]

    # lphom sin la columna de bajas, normalizado por filas, para compararlo.
    lp_sin_bajas = lp.drop(columns=["NET_EXITS"], errors="ignore")
    lp_sin_bajas = lp_sin_bajas.div(lp_sin_bajas.sum(axis=1), axis=0)

    # Las tres celdas con más diferencia, para el texto.
    largas = dif.stack().abs().sort_values(ascending=False).head(3)
    celdas = []
    for (origen, destino), _ in largas.items():
        celdas.append(
            f"{ETIQUETAS[origen]} en 2019 → {ETIQUETAS[destino]} en 2023 "
            f"({numero(lp_sin_bajas.loc[origen, destino] * 100)} % según lphom frente a "
            f"{numero(cis.loc[origen, destino] * 100)} % según el CIS)"
        )

    # ¿Coincide el destino más frecuente (idxmax: la columna con el valor
    # más alto de cada fila) de cada opción de 2019 en las dos fuentes?
    comunes = [f for f in ORDEN_ORIGEN if f in lp_sin_bajas.index and f in cis.index]
    columnas = [c for c in ORDEN_DESTINO if c in lp_sin_bajas.columns and c in cis.columns]
    coinciden = sum(
        lp_sin_bajas.loc[f, columnas].idxmax() == cis.loc[f, columnas].idxmax()
        for f in comunes
    )

    agrupadas = prov.loc[prov["agrupada_por_distrito"], "provincia"].tolist()
    texto = f"""## Validación de la inferencia ecológica con noviembre de 2019 a julio de 2023

**Qué es y por qué se hace.** El pre-registro (sección 4, paso 2) obliga a aplicar el método de inferencia ecológica a 2019→2023 y compararlo con el postelectoral de 2023 del CIS antes de usarlo en 2023→2026, y a publicar el resultado salga como salga. La inferencia ecológica estima cuántos votantes de cada opción en 2019 votaron a cada opción en 2023 a partir de los resultados por sección, sin datos individuales.

**Método.** `lphom` 0.3.5-7 (Romero, Pavía, Martín y Romero, 2020), opción `new_and_exit_voters = "raw"`, con {numero(r20['unidades'], 0)} unidades territoriales (secciones censales armonizadas entre las dos elecciones con un umbral de cambio de censo del 20 %). Se estima una matriz por provincia y se suman los votos estimados. En {len(agrupadas)} provincias ({', '.join(agrupadas) if agrupadas else 'ninguna'}) las unidades se agruparon por distrito censal por falta de memoria. Las decisiones están en `docs/decisiones.md` (02/12/2026).

**Comparación.** Para cada opción de 2019, el reparto de sus votantes en 2023 según `lphom` frente al declarado en el estudio 3420 del CIS (recuerdo de voto de 2019 y voto de 2023, ponderado con `PESO`). La columna de bajas del censo de `lphom` se quita, porque una encuesta no la observa, y sus filas se recalculan sin ella. Resumen fijado antes de ver los datos: media de las diferencias absolutas en puntos, ponderada por el tamaño de cada opción de 2019.

**Resultado.** La diferencia media es de {numero(r20['diferencia_media_puntos'])} puntos con el umbral del 20 % y de {numero(r10['diferencia_media_puntos'])} con el del 10 % (sensibilidad). El destino más frecuente de cada opción de 2019 es el mismo en las dos fuentes en {coinciden} de las {len(comunes)} opciones comparadas (Tabla @ y las dos siguientes), y las mayores diferencias están en {'; '.join(celdas)}.

**Tabla @**
*Transferencias de voto de noviembre de 2019 a julio de 2023 estimadas con lphom (porcentaje de cada opción de 2019)*

{_matriz(lp, ORDEN_ORIGEN, ORDEN_DESTINO + ['NET_EXITS'])}

{FUENTE_TRASVASES} Cada fila suma 100. La columna «Bajas del censo» recoge a los electores de 2019 que ya no están en el censo de 2023.

**Tabla @**
*Transferencias de voto de noviembre de 2019 a julio de 2023 declaradas en el CIS 3420 (porcentaje de cada opción de 2019)*

{_matriz(cis, ORDEN_ORIGEN, ORDEN_DESTINO)}

{FUENTE_TRASVASES} Cada fila suma 100. Entrevistas por fila (sin ponderar): {', '.join(f'{ETIQUETAS[k]} {numero(v, 0)}' for k, v in n_cis.items())}. Quedan fuera «no recuerda» y «no contesta».

**Tabla @**
*Diferencia entre lphom y el CIS 3420 (puntos porcentuales; lphom menos CIS)*

{_matriz(dif / 100, ORDEN_ORIGEN, ORDEN_DESTINO)}

{FUENTE_TRASVASES}

**Gráfico @**
*Diferencia entre lphom y el CIS 3420 en la matriz de transferencias (puntos porcentuales)*

![Diferencia entre lphom y el CIS](../figuras/diferencias_trasvases_2019_2023.png)

{FUENTE_TRASVASES} Rojo: lphom estima una transferencia mayor que la declarada en el CIS; azul: menor. Se etiquetan las celdas con 5 puntos o más.

**Lectura.** La comparación no mide el error de `lphom`, porque el CIS no es una referencia sin error. Los autores del método advierten que, por la poca fiabilidad de las respuestas retrospectivas, comparar sus estimaciones con encuestas no es una forma válida de validarlas (Romero et al., 2020). El recuerdo de voto acumula errores con el paso del tiempo y tiende a reconstruirse a partir de la intención de voto presente (Balaguer, 2010), y en 2023 el recuerdo de voto al PP y a Vox difiere de forma significativa de los resultados (Alaminos y Alaminos-Fernández, 2025). La diferencia observada es, por tanto, una discrepancia entre dos fuentes con errores distintos. Como medida interna, `lphom` da un índice de heterogeneidad (HETe) que resume cuánto se separan las secciones del supuesto de homogeneidad; su mediana entre provincias es {numero(r20['HETe_mediana_provincias'], 2)}. En la aplicación de los autores a la elección presidencial francesa de 2017, el HETe fue de 4,21 (Romero et al., 2020), lo que indica que en este caso el supuesto se cumple peor. Pavía y Romero (2024) proponen dos algoritmos más precisos que `lphom` en elecciones con matriz real conocida; el pre-registro fija `lphom`, y su uso como comprobación queda como posible ampliación.
"""
    return texto


# ---------------------------------------------------------------------
# 2026 con los provisionales: índices, H9, H7b, H1 (parcial), exploratorio
# ---------------------------------------------------------------------

FUENTE_PROV = ("Fuente: elaboración propia a partir de datos del Ministerio del Interior "
               "(resultados provisionales del 29-N, escrutinio del 99,99 % de las mesas, sin voto "
               "exterior, descargados el 02/12/2026; definitivos de 2019 y 2023).")
AVISO_PROV = ("**Datos provisionales.** Las cifras de 2026 de este apartado salen del escrutinio "
              "provisional y se recalcularán con los definitivos por mesa (regla de "
              "`docs/decisiones.md`, 02/12/2026).")


def e1_2026():
    nac = pd.read_csv(PROCESADOS / "indices_2019_2023" / "nacional.csv", dtype={"eleccion": str}).set_index("eleccion")
    n26 = pd.read_csv(PROCESADOS / "provisional_2026" / "nacional.csv").iloc[0]
    part = pd.read_csv(PROCESADOS / "serie_historica" / "participacion.csv", dtype={"eleccion": str}).set_index("eleccion")
    vol = pd.read_csv(PROCESADOS / "provisional_2026" / "volatilidad_2023_2026.csv").set_index("version")
    filas = []
    for e, nombre in [("201911", "Noviembre de 2019"), ("202307", "Julio de 2023")]:
        r = nac.loc[e]
        filas.append([nombre, f"{numero(part.loc[e, 'participacion_cer'])} %",
                      numero(r["nep_votos"], 2), numero(r["nep_escanos"], 2), numero(r["gallagher"], 2)])
    filas.append(["Noviembre de 2026 (provisional)", f"{numero(n26['participacion_cer'])} %",
                  numero(n26["nep_votos"], 2), numero(n26["nep_escanos"], 2), numero(n26["gallagher"], 2)])
    t = tabla_markdown(["Elección", "Participación sobre el CER", "Número efectivo (votos)",
                        "Número efectivo (escaños)", "Gallagher"], filas)
    return f"""## Noviembre de 2026: primeros índices

{AVISO_PROV}

La participación sobre el censo de residentes fue del {numero(n26['participacion_cer'])} %, {numero(part.loc['202611', 'salto_cer'])} puntos más que en julio de 2023. La volatilidad de Pedersen entre 2023 y 2026 es de {numero(vol.loc['a', 'total'], 2)} en la versión A (escisiones como partidos nuevos) y de {numero(vol.loc['b', 'total'], 2)} en la versión B (escisiones como continuación) (Tabla @).

**Tabla @**
*Participación, fragmentación y desproporcionalidad, 2019-2026*

{t}

{FUENTE_PROV} Participación: votantes sobre el censo de residentes en España (sin voto exterior).
"""


def h9():
    t = pd.read_csv(PROCESADOS / "serie_historica" / "h9.csv")
    vol = pd.read_csv(PROCESADOS / "serie_historica" / "volatilidad.csv")
    p = t.iloc[0]
    s = t.iloc[1]
    filas = []
    for nombre, x in [("Principal (participación desde 1986)", p), ("Sensibilidad (participación desde 1977)", s)]:
        filas.append([nombre, f"{numero(x['salto_2026_puntos'])} ({int(x['puesto_salto'])}.º de {int(x['saltos_en_serie'])})",
                      f"{numero(x['volatilidad_a_2026'], 2)} ({int(x['puesto_a'])}.º de {int(x['elecciones_a'])})",
                      f"{numero(x['volatilidad_b_2026'], 2)} ({int(x['puesto_b'])}.º de {int(x['elecciones_b'])})",
                      x["veredicto_provisional"]])
    tabla = tabla_markdown(["Especificación", "Salto de participación de 2026 (puntos y puesto)",
                            "Volatilidad A (puesto)", "Volatilidad B (puesto)", "Veredicto"], filas)
    b = vol[vol["version"] == "b"].sort_values("total", ascending=False).head(3)
    tres = "; ".join(f"{r.eleccion}: {numero(r.total, 2)}" for r in b.itertuples())
    return f"""## H9. Excepcionalidad histórica

{AVISO_PROV}

**Enunciado.** El salto de participación de 2026 está entre los dos mayores de la serie 1977-2026, y la volatilidad agregada no está entre las tres mayores.

**Regla pre-registrada.** Se apoya si el salto está entre los dos mayores y la volatilidad queda fuera de las tres mayores en las dos versiones; se refuta si el salto queda fuera de los dos mayores o la volatilidad está entre las tres mayores en las dos versiones; es no concluyente si las dos versiones de la volatilidad no coinciden.

**Datos y nivel.** Nación. Serie propia con los ficheros de Interior de todas las elecciones generales desde 1977. La participación sobre el censo de residentes es homogénea desde 1986, cuando el voto exterior aparece separado; la serie desde 1977 se informa como sensibilidad. La volatilidad se calcula con una tabla de equivalencias por par de elecciones; la versión B se ha contrastado elección a elección con la serie de Emanuele (`docs/decisiones.md`). 1977 no entra en el ranking de volatilidad porque no tiene elección anterior.

**Resultado.** Ver Tabla @. Las tres mayores volatilidades de la versión B son {tres}.

**Tabla @**
*H9: posición de 2026 en la serie histórica*

{tabla}

{FUENTE_PROV}

**Veredicto (provisional): {p['veredicto_provisional']}.** La sensibilidad con la serie desde 1977 da el mismo veredicto.

**Lectura.** El 29-N combina uno de los mayores aumentos de participación de la democracia con una volatilidad neta moderada. Como recuerda el plan (sección 2.4), la volatilidad agregada es un saldo neto y puede esconder movimientos individuales que se compensan; los trasvases (H1 y H7a) se estiman con los datos por sección.
"""


def h7b():
    r = pd.read_csv(PROCESADOS / "provisional_2026" / "h7b_resumen.csv")
    nombres = {"entera": "UPC entera", "sin_upc": "Sin UPC", "menos_nc": "UPC menos el voto de NC-bc de 2023"}
    filas = [[nombres[x.variante], int(x.izquierda_separadas), int(x.izquierda_agrupadas),
              f"{int(x.diferencia):+d}" if x.diferencia else "0", int(x.sumar2023_separadas),
              int(x.sumar2023_agrupadas), x.veredicto_variante] for x in r.itertuples()]
    tabla = tabla_markdown(["Perímetro", "Escaños izquierda (separadas)", "Escaños izquierda (agrupadas)",
                            "Diferencia", "Escaños Sumar 2023 (separadas)", "Escaños Sumar 2023 (agrupadas)",
                            "Veredicto"], filas)
    return f"""## H7b. Escaños de la izquierda con las candidaturas agrupadas

{AVISO_PROV}

**Enunciado.** Presentarse en más candidaturas reduce los escaños de la izquierda para los mismos votos.

**Regla pre-registrada.** Simulación D'Hondt por provincia, con la barrera del 3 %, sumando los votos de 2026 de las candidaturas que en 2023 iban dentro de Sumar. Se apoya si la izquierda obtiene al menos un escaño más agrupada; se refuta si no hay ningún escaño de diferencia. Determinista, sin intervalo.

**Datos y nivel.** Provincia. Candidaturas de 2026 que en 2023 iban dentro de Sumar, según la tabla de equivalencias cerrada antes de leer los votos: Frente Amplio, Podemos, Compromís: Front Valencià, Unidad del Pueblo Canario (UPC) y Drago Canarias. UPC incluye a Nueva Canarias, que en 2023 no iba en Sumar; por eso se calculan tres perímetros (`docs/desviaciones.md`, 02/12/2026).

**Resultado.** Ver Tabla @.

**Tabla @**
*H7b: escaños con las candidaturas separadas y agrupadas*

{tabla}

{FUENTE_PROV}

**Veredicto (provisional): {r['veredicto_provisional'].iloc[0]}.**

**Lectura.** Agrupadas, las candidaturas de Sumar 2023 ganarían un escaño, pero ese escaño lo pierde otro partido del grupo izquierda, de modo que el total del grupo no cambia. La simulación mide solo el efecto mecánico con los votos fijos: supone que todos los votos se habrían sumado, y la literatura muestra que una coalición no suma los votos de sus miembros (Gago Rivas, 2023; Gschwend y Hooghe, 2008). Es, por tanto, una cota superior del efecto.
"""


def h1_parcial():
    r = pd.read_csv(PROCESADOS / "h1" / "fuente_3584.csv").iloc[0]
    return f"""## H1. Movilización (resultado parcial)

**Enunciado.** Más de la mitad del aumento neto de votos de Vox entre 2023 y 2026 procede de personas que no votaron en 2023.

**Regla pre-registrada.** Tres fuentes (inferencia ecológica por secciones, preelectoral 3584 y postelectoral de 2026). Se apoya con una proporción mayor de 0,5 en al menos dos fuentes y el intervalo entero por encima de 0,5; se refuta con la proporción menor de 0,5 en al menos dos fuentes y el intervalo entero por debajo.

**Fuente disponible: preelectoral 3584.** Recuerdo de voto de 2023 cruzado con intención de voto en 2026, con el peso `PESO` ({numero(r['entrevistas_validas'], 0)} entrevistas válidas). La ganancia neta de Vox desde la no votación es de {numero(r['ganancia_neta_no_voto'] * 100)} puntos de la muestra, sobre un aumento neto de Vox de {numero(r['cambio_neto_vox'] * 100)} puntos: una proporción de {numero(r['proporcion'], 3)} {intervalo(r['ic_inf'], r['ic_sup'], decimales=3, en_puntos=False)}.

**Veredicto: pendiente.** Una sola fuente no decide H1. Faltan la inferencia ecológica por secciones (datos definitivos por mesa) y el postelectoral de 2026.

{FUENTE_CIS_3584}
"""


def exploratorio_participacion():
    r = pd.read_csv(PROCESADOS / "exploratorio" / "participacion_municipal_resumen.csv")
    filas = [[x.agrupacion, x.grupo, numero(x.municipios, 0), f"{numero(x.participacion_2023)} %",
              f"{numero(x.participacion_2026)} %", numero(x.cambio_puntos)] for x in r.itertuples()]
    tabla = tabla_markdown(["Agrupación", "Grupo", "Municipios", "Participación 2023",
                            "Participación 2026 (provisional)", "Cambio (puntos)"], filas)
    return f"""## Exploratorio: el salto de participación por municipio

**No pre-registrado.** Análisis descriptivo de municipios. No permite afirmar nada sobre las personas (falacia ecológica).

Participación sobre el censo de residentes de cada municipio en julio de 2023 (definitivos) y en noviembre de 2026 (provisionales), ponderada por el censo, por tramo de tamaño del municipio y por quintil de renta neta media por hogar del Atlas de renta del INE (datos de 2023) (Tabla @).

**Tabla @**
*Participación por tamaño y por renta media del municipio, 2023 y 2026*

{tabla}

{FUENTE_PROV} Renta: INE, Atlas de Distribución de Renta de los Hogares (edición de 2024, datos de 2023). Medias ponderadas por el censo de 2026. Quintiles de renta entre municipios.

**Lectura.** En 2023 la participación era más alta en los municipios pequeños; en 2026 se iguala en torno al 79-81 % en todos los tramos de tamaño, porque el aumento es mayor en los municipios medianos y grandes. Entre municipios, el aumento crece con la renta media.
"""


def exploratorio_bloques():
    n = pd.read_csv(PROCESADOS / "bloques" / "nacional.csv")
    inst = pd.read_csv(PROCESADOS / "serie_historica" / "institucionalizacion.csv", dtype={"eleccion": str})
    pd23 = pd.read_csv(PROCESADOS / "exploratorio" / "provisional_definitivo_2023_resumen.csv").iloc[0]
    filas = []
    for x in n.itertuples():
        nombre = x.par + ("" if x.cs_en_derecha else " (Cs fuera de los bloques)")
        filas.append([nombre, f"{numero(x.izquierda_antes)} → {numero(x.izquierda_despues)}",
                      f"{numero(x.derecha_antes)} → {numero(x.derecha_despues)}",
                      numero(x.volatilidad_total_b, 2), numero(x.volatilidad_entre_bloques, 2),
                      numero(x.saliencia, 2)])
    t1 = tabla_markdown(["Par", "Izquierda (%)", "Derecha (%)", "Volatilidad total (B)",
                         "Entre bloques", "Saliencia"], filas)
    sel = inst[inst["eleccion"].isin(["1986", "1993", "2004", "2011", "2015", "2016", "2019A", "2019N", "2023", "2026"])]
    filas2 = [[e, "—" if pd.isna(p) else numero(p, 1), numero(i, 1)] for e, p, i in zip(sel["eleccion"], sel["psi"], sel["innovacion"])]
    t2 = tabla_markdown(["Elección", "PSI (0-100)", "Innovación (% de voto)"], filas2)
    return f"""## Exploratorio: bloques, institucionalización y margen de los provisionales

**No pre-registrado.** Bloques de H7 del pre-registro; 2026 con los resultados provisionales.

**Volatilidad entre bloques.** Es la parte de la volatilidad total que cruza de un bloque a otro (Bartolini y Mair, 1990); su cociente con la total es la saliencia de la división (Emanuele, Marino y Angelucci, 2020) (Tabla @). Entre 2023 y 2026, la mitad del cambio neto cruza de bloque. Entre 2019 y 2023 la conclusión depende de dónde se sitúe a Cs, que desaparece en 2023.

**Tabla @**
*Volatilidad entre bloques, 2019-2026*

{t1}

{FUENTE_PROV} Porcentajes sobre votos a candidaturas.

**Institucionalización e innovación.** Índice PSI de Chiaramonte y Emanuele (2019), que combina volatilidad y regeneración de las tres últimas elecciones (por debajo de 85, sistema poco institucionalizado), e innovación de Emanuele y Chiaramonte (2018): voto de los partidos que superan el 1 % (Tabla @).

**Tabla @**
*Institucionalización e innovación del sistema de partidos, elecciones seleccionadas*

{t2}

{FUENTE_PROV}

**Margen de los provisionales.** En 2023, del escrutinio provisional al definitivo los porcentajes se movieron como máximo {numero(pd23['max_dif_puntos'], 2)} puntos (Pedersen entre versiones de {numero(pd23['pedersen_pro_def'], 2)}) y cambió {int(pd23['escanos_que_cambian'])} escaño, por el voto exterior. Los veredictos provisionales de 2026 tienen un margen mucho mayor que ese cambio.
"""


def exploratorio_trasvases_municipal():
    carpeta = PROCESADOS / "exploratorio" / "trasvases_municipal_2023_2026"
    r = pd.read_csv(carpeta / "resumen.csv").set_index("medida")["valor"]
    prop = pd.read_csv(carpeta / "lphom_proporciones.csv", index_col=0)
    filas_o = [f for f in ["PP", "PSOE", "VOX", "IZQUIERDA", "TERRITORIAL", "OTROS", "BLANCO_NULO",
                           "ABSTENCION", "NET_ENTRIES"] if f in prop.index]
    cols = [c for c in ["PP", "PSOE", "VOX", "IZQUIERDA", "TERRITORIAL", "OTROS", "BLANCO_NULO",
                        "ABSTENCION", "NET_EXITS"] if c in prop.columns]
    tabla = tabla_markdown(["2023 \\ 2026"] + [ETIQUETAS.get(c, c) for c in cols],
                           [[ETIQUETAS.get(f, f)] + [numero(100 * prop.loc[f, c]) for c in cols] for f in filas_o])

    def v(clave):
        return float(r[clave])

    h1 = pd.read_csv(PROCESADOS / "h1" / "fuente_3584.csv").iloc[0]
    return f"""## Exploratorio: avance de H1 y H7a con los provisionales por municipio

**No pre-registrado.** Inferencia ecológica con `lphom` (opción `raw`, una estimación por provincia) entre julio de 2023 (definitivos, sin voto exterior) y noviembre de 2026 (provisionales), con los {numero(v('municipios'), 0)} municipios como unidades. Sin intervalos de confianza. El contraste pre-registrado de H1 y H7a se hará por secciones con los resultados definitivos.

**Tabla @**
*Transferencias de voto 2023-2026 estimadas por municipio (% de cada origen)*

{tabla}

{FUENTE_PROV} Filas: opción en 2023; columnas: opción en 2026.

**Lectura.** Con esta matriz, la ganancia neta de Vox desde la no votación equivale a {numero(v('h1_proporcion'), 2)} de su aumento neto de votos, frente a {numero(h1['proporcion'], 2)} en la encuesta preelectoral 3584 (apartado de H1). De los votantes de Sumar en 2023 que no votan a las candidaturas de su grupo en 2026, entre {numero(v('h7a_cota_inferior_sin_territorial'), 2)} y {numero(v('h7a_cota_superior_con_territorial'), 2)} van al PSOE, a la abstención o a partidos de ámbito territorial: la horquilla es amplia porque la categoría territorial reúne candidaturas de grupos distintos. El HETe mediano por provincia es {numero(v('HETe_mediana_provincias'), 2)}. Las dos fuentes de H1 no coinciden, que es justamente lo que el pre-registro resuelve exigiendo dos fuentes concordantes; la estimación por secciones con los definitivos decidirá.
"""


def exploratorio_geografia():
    r = pd.read_csv(PROCESADOS / "exploratorio" / "geografia" / "resumen.csv")
    d = pd.read_csv(PROCESADOS / "exploratorio" / "geografia" / "resumen_distritos.csv")
    sel = r[r["agrupacion"].isin(["total", "tamaño"])]
    filas = [[x.grupo if x.agrupacion != "total" else "Total", numero(x.unidades, 0), numero(x.cambio_participacion),
              numero(x.cambio_PP), numero(x.cambio_PSOE), numero(x.cambio_VOX), numero(x.cambio_IZQ_PSOE),
              numero(x.cambio_SALF)] for x in sel.itertuples()]
    t1 = tabla_markdown(["Municipios", "N", "Participación", "PP", "PSOE", "Vox", "Izquierda del PSOE", "SALF"], filas)
    ciu = d[d["agrupacion"] == "ciudad"]
    filas2 = [[x.grupo.title(), numero(x.cambio_participacion), numero(x.cambio_PP), numero(x.cambio_PSOE),
               numero(x.cambio_VOX), numero(x.cambio_IZQ_PSOE)] for x in ciu.itertuples()]
    t2 = tabla_markdown(["Ciudad", "Participación", "PP", "PSOE", "Vox", "Izquierda del PSOE"], filas2)
    return f"""## Exploratorio: geografía del voto

**No pre-registrado.** Comparaciones entre municipios y distritos, con los resultados provisionales de 2026: no permiten afirmar nada sobre el comportamiento de las personas. Cambios de 2023 a 2026 en puntos (participación sobre el censo de residentes; partidos sobre votos a candidaturas), medias ponderadas por el censo de 2026 (Tabla @, Tabla @, Gráfico @ y Gráfico @).

**Tabla @**
*Cambio de la participación y del voto por tamaño del municipio, 2023-2026 (puntos)*

{t1}

{FUENTE_PROV}

**Tabla @**
*Cambio de la participación y del voto en las ciudades con distritos, 2023-2026 (puntos)*

{t2}

{FUENTE_PROV}

**Gráfico @**
*Cambio de la participación por municipio, 2023-2026*

![Cambio de la participación por municipio](../figuras/geografia_cambio_participacion.png)

{FUENTE_PROV} Contornos: INE, secciones censales a 1-1-2025, unidas por municipio.

**Gráfico @**
*Cambio del porcentaje de Vox por municipio, 2023-2026*

![Cambio de Vox por municipio](../figuras/geografia_cambio_vox.png)

{FUENTE_PROV} Contornos: INE, secciones censales a 1-1-2025, unidas por municipio.
"""


def h2_sensibilidad():
    h = pd.read_csv(PROCESADOS / "h2" / "municipal.csv")
    filas = [[x.especificacion, numero(x.efecto_10_puntos, 2), intervalo(x.ic95_inf, x.ic95_sup, decimales=2, en_puntos=False),
              numero(x.p_valor, 3), numero(x.r2, 3), x.veredicto_regla_h2] for x in h.itertuples()]
    t = tabla_markdown(["Especificación", "Efecto por 10 puntos de 18-34", "IC 95 %", "p", "R²", "Regla de H2"], filas)
    return f"""## H2. Participación y edad (sensibilidad municipal provisional)

**Enunciado.** La participación subió más en las secciones con más población de 18 a 34 años, con la participación de 2023 controlada.

**Estado.** El contraste pre-registrado es por sección con los resultados definitivos y queda pendiente. El pre-registro prevé repetir la regresión por municipio como sensibilidad; aquí se adelanta con los provisionales: regresión lineal ponderada por el censo, con errores agrupados por provincia, controlando la participación de 2023, la renta media por hogar (INE, 2023) y el tamaño del municipio (Tabla @).

**Tabla @**
*H2, sensibilidad municipal: cambio de participación por cada 10 puntos más de población de 18 a 34 años*

{t}

{FUENTE_PROV} Población por edad: INE, Censo anual de población a 1-1-2026, en grupos quinquenales; el grupo de 18 a 34 se estima con 2/5 del de 15 a 19 (`docs/desviaciones.md`, 03/12/2026).

**Lectura.** La sensibilidad no es robusta a la definición del grupo de edad: con el grupo estimado apoyaría la hipótesis y con el de 20 a 34 años medido sería no concluyente. No decide el veredicto.
"""


def reproducibilidad():
    filas = [
        ["Participación, fragmentación y desproporcionalidad (línea de base)", "`estudio.indices.linea_base`", "`datos/procesados/indices_2019_2023/nacional.csv`"],
        ["Volatilidad de Pedersen y componentes", "`estudio.indices.linea_base`", "`datos/procesados/indices_2019_2023/volatilidad.csv`"],
        ["H10", "`estudio.modelos.ejecutar_h10`", "`datos/procesados/h10/resultados.csv`"],
        ["Transferencias de voto 2019-2023 y comparación con el CIS", "`estudio.trasvases.validacion_2019_2023`", "`datos/procesados/trasvases_2019_2023/`"],
        ["Índices de 2026 (provisionales)", "`estudio.indices.provisional_2026`", "`datos/procesados/provisional_2026/`"],
        ["Serie de participación 1977-2026", "`estudio.indices.serie_participacion`", "`datos/procesados/serie_historica/participacion.csv`"],
        ["Serie de volatilidad 1977-2026", "`estudio.indices.serie_historica`", "`datos/procesados/serie_historica/volatilidad.csv`"],
        ["H9", "`estudio.modelos.h9`", "`datos/procesados/serie_historica/h9.csv`"],
        ["H7b", "`estudio.modelos.h7b`", "`datos/procesados/provisional_2026/h7b_resumen.csv`"],
        ["H1 (fuente 3584)", "`estudio.modelos.h1_cis`", "`datos/procesados/h1/fuente_3584.csv`"],
        ["Exploratorio: participación por municipio", "`estudio.exploratorio.participacion_municipal`", "`datos/procesados/exploratorio/`"],
        ["Volatilidad entre bloques", "`estudio.indices.bloques`", "`datos/procesados/bloques/`"],
        ["Institucionalización e innovación", "`estudio.indices.institucionalizacion`", "`datos/procesados/serie_historica/institucionalizacion.csv`"],
        ["Transferencias 2023-2026 por municipio (exploratorio)", "`estudio.trasvases.municipal_2023_2026`", "`datos/procesados/exploratorio/trasvases_municipal_2023_2026/`"],
        ["Geografía del voto (exploratorio)", "`estudio.exploratorio.geografia_voto`", "`datos/procesados/exploratorio/geografia/`"],
        ["H2, sensibilidad municipal", "`estudio.modelos.h2_municipal`", "`datos/procesados/h2/municipal.csv`"],
        ["Provisional frente a definitivo (2023)", "`estudio.exploratorio.provisional_definitivo_2023`", "`datos/procesados/exploratorio/`"],
        ["Gráficos", "`estudio.graficos.figuras`", "`informe/figuras/`"],
        ["Texto y tablas de este informe", "`estudio.informe.generar`", "`informe/generado/`"],
    ]
    return "## Anexo de reproducibilidad\n\nTodas las cifras, tablas y gráficos del informe salen de los programas siguientes. El orden completo está en `estudio.reproducir`.\n\n" + tabla_markdown(["Resultado", "Programa", "Fichero"], filas) + "\n"


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    piezas = {
        "linea_base.md": linea_base(),
        "h10.md": h10(),
        "e1_2026.md": e1_2026(),
        "h9.md": h9(),
        "h7b.md": h7b(),
        "h1_parcial.md": h1_parcial(),
        "exploratorio_participacion.md": exploratorio_participacion(),
        "exploratorio_bloques.md": exploratorio_bloques(),
        "exploratorio_trasvases_municipal.md": exploratorio_trasvases_municipal(),
        "exploratorio_geografia.md": exploratorio_geografia(),
        "h2_sensibilidad.md": h2_sensibilidad(),
        "validacion_trasvases.md": validacion_trasvases(),
        "reproducibilidad.md": reproducibilidad(),
    }
    for nombre, texto in piezas.items():
        (SALIDA / nombre).write_text(texto, encoding="utf-8")
        print("escrito", SALIDA / nombre)


if __name__ == "__main__":
    main()
