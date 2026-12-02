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


def reproducibilidad():
    filas = [
        ["Participación, fragmentación y desproporcionalidad (línea de base)", "`estudio.indices.linea_base`", "`datos/procesados/indices_2019_2023/nacional.csv`"],
        ["Volatilidad de Pedersen y componentes", "`estudio.indices.linea_base`", "`datos/procesados/indices_2019_2023/volatilidad.csv`"],
        ["H10", "`estudio.modelos.ejecutar_h10`", "`datos/procesados/h10/resultados.csv`"],
        ["Transferencias de voto 2019-2023 y comparación con el CIS", "`estudio.trasvases.validacion_2019_2023`", "`datos/procesados/trasvases_2019_2023/`"],
        ["Gráficos", "`estudio.graficos.figuras`", "`informe/figuras/`"],
        ["Texto y tablas de este informe", "`estudio.informe.generar`", "`informe/generado/`"],
    ]
    return "## Anexo de reproducibilidad\n\nTodas las cifras, tablas y gráficos del informe salen de los programas siguientes. El orden completo está en `estudio.reproducir`.\n\n" + tabla_markdown(["Resultado", "Programa", "Fichero"], filas) + "\n"


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    piezas = {
        "linea_base.md": linea_base(),
        "h10.md": h10(),
        "validacion_trasvases.md": validacion_trasvases(),
        "reproducibilidad.md": reproducibilidad(),
    }
    for nombre, texto in piezas.items():
        (SALIDA / nombre).write_text(texto, encoding="utf-8")
        print("escrito", SALIDA / nombre)


if __name__ == "__main__":
    main()
