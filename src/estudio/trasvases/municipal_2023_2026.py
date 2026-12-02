"""EXPLORATORIO (no pre-registrado): avance de H1 y H7a con la inferencia
ecológica por MUNICIPIOS, de julio de 2023 a noviembre de 2026.

Origen: julio de 2023, definitivos de Interior (ficheros de mesa, sin
CERA), con las mesas sumadas por municipio. Destino: noviembre de 2026,
resultados PROVISIONALES de la web de Interior, por municipio (sin CERA).
Método: lphom con new_and_exit_voters = "raw", una estimación por
provincia, y las matrices de votos de las provincias se suman (como en
la validación 2019→2023).

El contraste pre-registrado de H1 y H7a sigue siendo por secciones y con
los definitivos. Esto es solo un avance exploratorio, sin bootstrap (no
lleva intervalos) y así se etiqueta en todas las salidas.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.trasvases.municipal_2023_2026

Escribe en datos/procesados/exploratorio/trasvases_municipal_2023_2026/.
Origen de los datos: Ministerio del Interior (2026: provisional,
descarga del 02/12/2026).
"""

from pathlib import Path

import pandas as pd

from estudio.indices.volatilidad import leer_equivalencias
from estudio.leer.interior import (
    leer_candidaturas, leer_mesas, leer_votos, leer_votos_provincia,
)
from estudio.leer.provisionales import (
    candidaturas, leer_json, resumen_ambito, votos_por_agrupacion,
)
from estudio.trasvases.agregar import votos_por_unidad
from estudio.trasvases.categorias import categorias_candidaturas
from estudio.trasvases.ejecutar import ejecutar_por_provincia

# Carpeta raíz del proyecto (tres niveles por encima de este fichero).
RAIZ = Path(__file__).resolve().parents[3]
# ZIP de mesas de julio de 2023 (definitivos de Interior).
ZIP_2023 = RAIZ / "datos" / "originales" / "interior" / "congreso_202307" / "02202307_MESA.zip"
# Carpeta con los JSON provisionales de 2026.
JSON_2026 = RAIZ / "datos" / "originales" / "interior" / "congreso_202611_provisional" / "json"
# Lista de candidaturas de la web de 2026 (código de partido -> agrupación).
CANDIDATURAS_2026 = JSON_2026 / "candidaturas_getPartidosColorAgrup.json"
# Totales nacionales provisionales de 2026 (para comprobar las sumas).
NACIONAL_2026 = JSON_2026 / "nacional_1.json"
# Tabla de equivalencias de candidaturas de 2023 a 2026.
EQUIVALENCIAS = RAIZ / "datos" / "equivalencias" / "candidaturas_2023_2026.csv"
# Carpeta de resultados.
SALIDA = RAIZ / "datos" / "procesados" / "exploratorio" / "trasvases_municipal_2023_2026"
# Carpeta de entradas y salidas de R de cada provincia (no va a git).
INTERMEDIOS = RAIZ / "datos" / "intermedios" / "exploratorio" / "trasvases_municipal_2023_2026"

# Columnas de las dos tablas, en este orden fijo.
CATEGORIAS = ["PP", "PSOE", "VOX", "IZQUIERDA", "TERRITORIAL", "OTROS",
              "BLANCO_NULO", "ABSTENCION"]

# 2023: grupos de la VERSIÓN A de la tabla (grupo_a) que se pasan a
# categorias_candidaturas. Las claves y los valores son iguales porque
# esa función ya traduce "SUMAR" -> IZQUIERDA; el diccionario solo
# filtra. Así IZQUIERDA es solo Sumar, como dice la regla 2 de la
# validación externa (docs/desviaciones.md). NC-bc, Recortes Cero y UPN,
# que en la versión B se unen a SUMAR o al PP, pasan por la regla
# territorial (TERRITORIAL si solo se presentan en una comunidad).
CATEGORIA_POR_GRUPO_A_2023 = {
    "PP": "PP",
    "PSOE": "PSOE",
    "VOX": "VOX",
    "SUMAR": "SUMAR",
}

# 2026: categoría según el grupo de la VERSIÓN B de la tabla (grupo_b).
# IZQUIERDA = todas las candidaturas del grupo SUMAR+NC (regla 2) y PP
# incluye UPN-PP de Navarra (grupo PP+UPN).
CATEGORIA_POR_GRUPO_B_2026 = {
    "PP+UPN": "PP",
    "PSOE": "PSOE",
    "VOX": "VOX",
    "SUMAR+NC": "IZQUIERDA",
}

# Municipios de 2026 que no existían en 2023 -> municipio del que se
# segregaron. Usansolo (48916) salió de Galdakao (48036): el censo de
# Galdakao en 2023 (23.871) es casi la suma de los dos en 2026 (20.066 +
# 3.631 de censo INE).
FUSIONES_2026 = {"48916": "48036"}


# ---------------------------------------------------------------------
# 2023
# ---------------------------------------------------------------------

def categorias_2023(eq):
    """Diccionario {cod_cand: categoría} de las candidaturas de 2023.

    Reutiliza categorias_candidaturas (la de la validación 2019→2023).
    Esa función mira la columna grupo_b; aquí se le pasa una copia de la
    tabla en la que grupo_b se ha sustituido por grupo_a (solo PP, PSOE,
    VOX y SUMAR; la función ya traduce "SUMAR" -> IZQUIERDA).
    """
    # Copia de las filas de 2023 de la tabla de equivalencias.
    eq23 = eq[eq["eleccion"] == "202307"].copy()
    # grupo_b pasa a ser el grupo A traducido; lo que no está en el
    # diccionario queda vacío (NaN) y pasará por la regla territorial.
    eq23["grupo_b"] = eq23["grupo_a"].map(CATEGORIA_POR_GRUPO_A_2023)
    # Candidaturas de 2023 (cada una con su cabecera nacional).
    cands = leer_candidaturas(ZIP_2023)
    # Votos por provincia: dan en qué comunidades se presenta cada una.
    votos_prov = leer_votos_provincia(ZIP_2023)
    # Llamada a la función ya existente, con la tabla modificada.
    return categorias_candidaturas(cands, votos_prov, eq23, "202307")


def tabla_2023(eq):
    """Tabla municipio x categoría de 2023 (mesas sin CERA sumadas por
    municipio). Índice: "M" + código INE del municipio (5 cifras)."""
    # Mesas y votos por mesa de 2023.
    mesas = leer_mesas(ZIP_2023)
    votos = leer_votos(ZIP_2023)
    # Secciones de 2023 sin el CERA (las filas del CERA no tienen sección).
    secciones = mesas.loc[~mesas["es_cera"], "seccion_ine"].unique()
    # Tabla de unidades como la de armonizar.unidades: cada sección va a
    # su municipio ("M" + los 5 primeros caracteres de la sección).
    df_unidades = pd.DataFrame({
        "seccion_ine": secciones,
        "momento": "antes",
        "unidad": ["M" + s[:5] for s in secciones],
    })
    # Suma por unidad y categoría con la función de agregar.py.
    tabla = votos_por_unidad(mesas, votos, categorias_2023(eq), df_unidades, "antes")
    # Las columnas en el orden fijo; si falta alguna, se crea con ceros.
    return tabla.reindex(columns=CATEGORIAS, fill_value=0)


# ---------------------------------------------------------------------
# 2026
# ---------------------------------------------------------------------

def municipios_2026():
    """Lee los JSON provinciales de municipios de 2026 (campo «pro»).

    Devuelve dos tablas:
    - totales: una fila por municipio con municipio_ine, ccaa, censo,
      votantes, votos_blanco y votos_nulos;
    - partidos: una fila por municipio y código de partido, con votos.
    """
    # Listas donde se van guardando las filas.
    filas_totales = []
    filas_partidos = []
    # Un fichero por provincia; sorted para leerlos siempre en el mismo orden.
    for ruta in sorted(JSON_2026.glob("provincia_[0-9][0-9]_municipios.json")):
        # Cada fichero tiene los municipios de la provincia en «mapa».
        for m in leer_json(ruta)["mapa"]:
            # Bloque con las cifras del escrutinio del municipio.
            e = m["escrutinio"]
            # Comunidad autónoma: el «padre» de nivel 20.
            ccaa = next(p["codigo"] for p in m["padres"] if p["nivel"] == 20)
            # Una fila de totales del municipio.
            filas_totales.append({
                "municipio_ine": m["codigo"],
                "ccaa": ccaa,
                "censo": e["censoNocheEscrutado"]["pro"],
                "votantes": e["votosTotales"]["pro"],
                "votos_blanco": e["votosBlancos"]["pro"],
                "votos_nulos": e["votosNulos"]["pro"],
            })
            # Una fila por cada partido del municipio.
            for p in e["partidos"]:
                filas_partidos.append({
                    "municipio_ine": m["codigo"],
                    "ccaa": ccaa,
                    "codigo": p["codigo"],
                    "votos": p["votos"]["pro"],
                })
    # Se convierten las dos listas en tablas de pandas.
    totales = pd.DataFrame(filas_totales)
    partidos = pd.DataFrame(filas_partidos)
    # Las filas de relleno de código "00" se quitan, pero solo si están
    # vacías (como en provisionales.partidos_ambito).
    vacias = partidos["codigo"] == "00"
    # Si alguna fila "00" tuviera votos, se para con un error.
    if (partidos.loc[vacias, "votos"] != 0).any():
        raise ValueError("Hay filas con código '00' que tienen votos")
    # Se devuelven las dos tablas, ya sin las filas de relleno.
    return totales, partidos[~vacias].reset_index(drop=True)


def categorias_2026(partidos, eq):
    """Diccionario {código de partido de la web: categoría} de 2026.

    1. Cada código de partido va a su agrupación nacional
       (getPartidosColorAgrup). En la tabla de equivalencias de 2026
       el cod_cand es esa agrupación.
    2. Grupo B de la agrupación -> PP, PSOE, VOX o IZQUIERDA.
    3. Si no, regla territorial: la agrupación aparece en municipios de
       una sola comunidad autónoma -> TERRITORIAL. El resto, OTROS.
    """
    # Tabla de candidaturas de la web: código, siglas, nombre, agrupación.
    cands = candidaturas(CANDIDATURAS_2026)
    # Diccionario {código de partido: agrupación}.
    a_agrupacion = dict(zip(cands["codigo"], cands["agrupacion"]))
    # Si algún código de los municipios no está en la lista, error.
    faltan = set(partidos["codigo"]) - set(a_agrupacion)
    if faltan:
        raise ValueError(f"Códigos sin agrupación: {sorted(faltan)}")
    # Filas de 2026 de la tabla de equivalencias, como {agrupación: grupo B}.
    eq26 = eq[eq["eleccion"] == "202611"]
    grupo_b = dict(zip(eq26["cod_cand"], eq26["grupo_b"]))
    # Número de comunidades distintas en las que aparece cada agrupación.
    presencia = partidos[["codigo", "ccaa"]].copy()
    presencia["agrupacion"] = presencia["codigo"].map(a_agrupacion)
    n_ccaa = presencia.groupby("agrupacion")["ccaa"].nunique().to_dict()
    # Categoría de cada agrupación.
    categoria_agrupacion = {}
    for agr in set(a_agrupacion.values()):
        # Grupo B de la agrupación (None si no está en la tabla).
        grupo = grupo_b.get(agr)
        if grupo in CATEGORIA_POR_GRUPO_B_2026:
            categoria_agrupacion[agr] = CATEGORIA_POR_GRUPO_B_2026[grupo]
        elif n_ccaa.get(agr, 0) == 1:
            categoria_agrupacion[agr] = "TERRITORIAL"
        else:
            categoria_agrupacion[agr] = "OTROS"
    # Cada código de partido hereda la categoría de su agrupación.
    return {cod: categoria_agrupacion[agr] for cod, agr in a_agrupacion.items()}


def tabla_2026(eq):
    """Tabla municipio x categoría de 2026 (provisionales). Índice:
    "M" + código INE del municipio."""
    # Totales y votos por partido de cada municipio.
    totales, partidos = municipios_2026()
    # Categoría de cada fila de votos.
    partidos["categoria"] = partidos["codigo"].map(categorias_2026(partidos, eq))
    # Municipios nuevos desde 2023: se suman al municipio del que salieron,
    # para que el territorio sea el mismo en los dos años. .replace solo
    # cambia los códigos que están en el diccionario.
    partidos["municipio_ine"] = partidos["municipio_ine"].replace(FUSIONES_2026)
    totales["municipio_ine"] = totales["municipio_ine"].replace(FUSIONES_2026)
    # Totales sumados por municipio (ya con los municipios fusionados).
    totales = totales.groupby("municipio_ine", as_index=False)[
        ["censo", "votantes", "votos_blanco", "votos_nulos"]].sum()
    # Suma de votos por municipio y categoría (categorías en columnas).
    tabla = partidos.pivot_table(
        index="municipio_ine", columns="categoria", values="votos",
        aggfunc="sum", fill_value=0,
    )
    # Totales con el código de municipio como índice, alineados con la tabla.
    t = totales.set_index("municipio_ine").reindex(tabla.index)
    # Comprobación: votantes = blanco + nulos + votos a candidaturas.
    if not (t["votantes"] == t["votos_blanco"] + t["votos_nulos"] + tabla.sum(axis=1)).all():
        raise ValueError("En algún municipio los votantes no cuadran con sus votos")
    # Blanco y nulo juntos.
    tabla["BLANCO_NULO"] = t["votos_blanco"] + t["votos_nulos"]
    # Abstención = censo escrutado - votantes.
    tabla["ABSTENCION"] = t["censo"] - t["votantes"]
    # Mismo formato de índice que en 2023: "M" + código.
    tabla.index = "M" + tabla.index
    # Sin nombre en el eje de columnas, columnas en orden fijo, filas ordenadas.
    tabla.columns.name = None
    return tabla.reindex(columns=CATEGORIAS, fill_value=0).sort_index()


# ---------------------------------------------------------------------
# Las dos tablas juntas
# ---------------------------------------------------------------------

def tablas():
    """Tablas de 2023 y 2026 con los mismos municipios y en el mismo orden.

    Quita los municipios con censo escrutado 0 en 2026 (mesa sin
    transmitir) y los que solo están en uno de los dos años.
    Devuelve (origen, destino, excluidos): excluidos es una tabla con los
    municipios quitados, el motivo y sus votantes de cada año (para
    comprobar las sumas con los totales nacionales).
    """
    # Tabla de equivalencias, toda como texto.
    eq = leer_equivalencias(EQUIVALENCIAS)
    # Las dos tablas completas.
    t23 = tabla_2023(eq)
    t26 = tabla_2026(eq)
    # Censo de 2026 de cada municipio = suma de la fila (votos + abstención).
    censo26 = t26.sum(axis=1)
    # Municipios con censo 0 en 2026.
    sin_censo = censo26.index[censo26 == 0]
    # Municipios presentes en los dos años y con censo en 2026.
    comunes = t23.index.intersection(t26.index).difference(sin_censo).sort_values()
    # Tabla de excluidos: una fila por municipio quitado.
    filas = []
    for u in t23.index.union(t26.index).difference(comunes):
        # Motivo de la exclusión.
        if u in sin_censo:
            motivo = "censo 2026 = 0 (mesa sin transmitir)"
        elif u not in t26.index:
            motivo = "solo en 2023"
        else:
            motivo = "solo en 2026"
        # Fila del informe: código y motivo.
        fila = {"unidad": u, "motivo": motivo}
        # Votos de cada categoría en cada año (0 si no está ese año).
        for anio, t in [(2023, t23), (2026, t26)]:
            for cat in CATEGORIAS:
                fila[f"{cat}_{anio}"] = int(t.loc[u, cat]) if u in t.index else 0
            # Votantes = todas las categorías menos la abstención.
            fila[f"votantes_{anio}"] = sum(
                fila[f"{cat}_{anio}"] for cat in CATEGORIAS if cat != "ABSTENCION")
        filas.append(fila)
    # Columnas de la tabla de excluidos (también si no hay ninguno).
    columnas = ["unidad", "motivo"] + [
        f"{c}_{a}" for a in (2023, 2026) for c in CATEGORIAS + ["votantes"]]
    excluidos = pd.DataFrame(filas, columns=columnas)
    # Las dos tablas solo con los municipios comunes, en el mismo orden.
    return t23.loc[comunes], t26.loc[comunes], excluidos


# ---------------------------------------------------------------------
# Comprobación con los totales nacionales
# ---------------------------------------------------------------------

def totales_nacionales_2023():
    """Votantes y votos por categoría de 2023 en toda España, sin CERA,
    calculados mesa a mesa (sin pasar por los municipios)."""
    # Tabla de equivalencias y categorías de 2023.
    eq = leer_equivalencias(EQUIVALENCIAS)
    categoria_de = categorias_2023(eq)
    # Mesas y votos sin las filas del CERA.
    mesas = leer_mesas(ZIP_2023)
    mesas = mesas[~mesas["es_cera"]]
    votos = leer_votos(ZIP_2023)
    votos = votos[~votos["es_cera"]]
    # Votos de cada categoría: suma de los votos de sus candidaturas.
    por_categoria = votos.groupby(votos["cod_cand"].map(categoria_de))["votos"].sum()
    # Blanco y nulo.
    por_categoria["BLANCO_NULO"] = mesas["votos_blanco"].sum() + mesas["votos_nulos"].sum()
    # Votantes = blanco + nulos + votos a candidaturas.
    votantes = int(mesas[["votos_blanco", "votos_nulos", "votos_candidaturas"]].sum().sum())
    return votantes, por_categoria


def totales_nacionales_2026():
    """Votantes y votos por categoría de 2026 según el JSON NACIONAL de la
    web (fuente distinta de los JSON de municipios)."""
    # Respuesta nacional de la web.
    datos = leer_json(NACIONAL_2026)
    # Votantes, blancos y nulos provisionales de España.
    r = resumen_ambito(datos)
    # Votos por agrupación nacional.
    agr = votos_por_agrupacion(datos, candidaturas(CANDIDATURAS_2026))
    # Categoría de cada agrupación: la de su código de partido cabecera
    # (el código de la agrupación es el de su candidatura cabecera).
    _, partidos = municipios_2026()
    categoria_de = categorias_2026(partidos, leer_equivalencias(EQUIVALENCIAS))
    # Suma por categoría.
    por_categoria = agr.groupby(agr["agrupacion"].map(categoria_de))["votos"].sum()
    # Blanco y nulo.
    por_categoria["BLANCO_NULO"] = r["votos_blanco"] + r["votos_nulos"]
    return r["votantes"], por_categoria


def comprobar_sumas(tabla, excluidos, anio, votantes_nac, por_categoria_nac):
    """Comprueba que la tabla, más los municipios excluidos, suma los
    votantes nacionales, y que cada categoría de votos suma su total
    nacional. Devuelve una tabla con las cifras comparadas."""
    # Columna de votantes excluidos del año que toca.
    excl = int(excluidos[f"votantes_{anio}"].sum())
    # Votantes de la tabla = todas las columnas menos la abstención.
    votantes_tabla = int(tabla.drop(columns="ABSTENCION").sum().sum())
    # Filas del informe: votantes y cada categoría.
    filas = [{"anio": anio, "concepto": "votantes", "tabla": votantes_tabla,
              "excluidos": excl, "nacional": int(votantes_nac)}]
    for cat in CATEGORIAS:
        # La abstención no tiene total nacional independiente.
        if cat == "ABSTENCION":
            continue
        filas.append({"anio": anio, "concepto": cat, "tabla": int(tabla[cat].sum()),
                      "excluidos": int(excluidos[f"{cat}_{anio}"].sum()),
                      "nacional": int(por_categoria_nac.get(cat, 0))})
    informe = pd.DataFrame(filas)
    # Diferencia de cada fila: nacional - (tabla + excluidos).
    informe["diferencia"] = informe["nacional"] - informe["tabla"] - informe["excluidos"]
    # Tiene que ser 0 en todas las filas; si no, se para con un error.
    if (informe["diferencia"] != 0).any():
        raise ValueError(f"{anio}: las sumas no cuadran con el total nacional:\n{informe}")
    return informe


# ---------------------------------------------------------------------
# Medidas exploratorias
# ---------------------------------------------------------------------

def medida_h1(votos, origen, destino):
    """Medida de H1 con la matriz de votos (filas 2023, columnas 2026).

    Ganancia neta de Vox desde la no votación =
      (ABSTENCION→VOX + NET_ENTRIES→VOX) − (VOX→ABSTENCION + VOX→NET_EXITS),
    dividida por (votos de Vox en 2026 − votos de Vox en 2023).
    """
    # Entradas desde la no votación (NET_ENTRIES cuenta 0 si la fila no existe).
    entradas = votos.loc["ABSTENCION", "VOX"] + (
        votos.loc["NET_ENTRIES", "VOX"] if "NET_ENTRIES" in votos.index else 0)
    # Salidas a la no votación (NET_EXITS cuenta 0 si la columna no existe).
    salidas = votos.loc["VOX", "ABSTENCION"] + (
        votos.loc["VOX", "NET_EXITS"] if "NET_EXITS" in votos.columns else 0)
    # Aumento neto de Vox, con las tablas de entrada.
    aumento = destino["VOX"].sum() - origen["VOX"].sum()
    return {
        "h1_entradas_desde_no_votacion": float(entradas),
        "h1_salidas_a_no_votacion": float(salidas),
        "h1_ganancia_neta_no_votacion": float(entradas - salidas),
        "h1_aumento_neto_vox": float(aumento),
        "h1_proporcion": float((entradas - salidas) / aumento),
    }


def medida_h7a(votos):
    """Medida de H7a con la matriz de votos.

    De los votantes de IZQUIERDA en 2023 que no votan IZQUIERDA en 2026
    (sin contar las bajas del censo, NET_EXITS, en el denominador),
    proporción que va a PSOE, a TERRITORIAL de izquierda o a la abstención.
    TERRITORIAL mezcla candidaturas de izquierda y de otros grupos, así
    que se dan dos cotas: con TERRITORIAL entera y sin ella.
    """
    # Fila de los votantes de IZQUIERDA de 2023.
    fila = votos.loc["IZQUIERDA"]
    # Bajas del censo (0 si la columna no existe).
    bajas = fila.get("NET_EXITS", 0)
    # Denominador: la fila entera menos los que siguen y menos las bajas.
    denominador = fila.sum() - fila["IZQUIERDA"] - bajas
    # Cota inferior: solo PSOE y abstención.
    inferior = fila["PSOE"] + fila["ABSTENCION"]
    # Cota superior: además, toda TERRITORIAL.
    superior = inferior + fila["TERRITORIAL"]
    return {
        "h7a_votantes_izquierda_2023": float(fila.sum()),
        "h7a_siguen_izquierda": float(fila["IZQUIERDA"]),
        "h7a_bajas_censo": float(bajas),
        "h7a_denominador": float(denominador),
        "h7a_a_psoe": float(fila["PSOE"]),
        "h7a_a_territorial": float(fila["TERRITORIAL"]),
        "h7a_a_abstencion": float(fila["ABSTENCION"]),
        "h7a_cota_inferior_sin_territorial": float(inferior / denominador),
        "h7a_cota_superior_con_territorial": float(superior / denominador),
    }


# ---------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------

def main():
    # 1. Tablas de los dos años con los mismos municipios.
    origen, destino, excluidos = tablas()
    # 2. Comprobación con los totales nacionales de cada año.
    v23, c23 = totales_nacionales_2023()
    v26, c26 = totales_nacionales_2026()
    sumas = pd.concat([
        comprobar_sumas(origen, excluidos, 2023, v23, c23),
        comprobar_sumas(destino, excluidos, 2026, v26, c26),
    ], ignore_index=True)
    # 3. lphom por provincia y suma de las matrices de votos.
    r = ejecutar_por_provincia(origen, destino, INTERMEDIOS, "municipal")
    # R devuelve las columnas en orden alfabético: se ponen en el orden
    # de CATEGORIAS, con NET_ENTRIES al final de las filas y NET_EXITS al
    # final de las columnas.
    filas = CATEGORIAS + ["NET_ENTRIES"]
    columnas = CATEGORIAS + ["NET_EXITS"]
    for clave in ["votos", "proporciones"]:
        r[clave] = r[clave].reindex(index=filas, columns=columnas, fill_value=0)
    # 4. Escritura de resultados.
    SALIDA.mkdir(parents=True, exist_ok=True)
    origen.to_csv(SALIDA / "tabla_2023.csv")
    destino.to_csv(SALIDA / "tabla_2026_provisional.csv")
    excluidos.to_csv(SALIDA / "municipios_excluidos.csv", index=False)
    sumas.to_csv(SALIDA / "comprobacion_totales.csv", index=False)
    r["votos"].to_csv(SALIDA / "lphom_votos.csv")
    r["proporciones"].to_csv(SALIDA / "lphom_proporciones.csv")
    r["provincias"].to_csv(SALIDA / "lphom_provincias.csv", index=False)
    # Resumen: datos de la estimación y las dos medidas.
    provincias = r["provincias"]
    resumen = {
        "etiqueta": "EXPLORATORIO, no pre-registrado; 2026 PROVISIONAL (descarga 02/12/2026)",
        "unidades": "municipios",
        "municipios": len(origen),
        "municipios_excluidos": len(excluidos),
        "provincias": len(provincias),
        "HETe_mediana_provincias": float(provincias["HETe"].median()),
        "HETe_min": float(provincias["HETe"].min()),
        "HETe_max": float(provincias["HETe"].max()),
        "provincias_agrupadas": ",".join(
            provincias.loc[provincias["agrupada_por_distrito"], "provincia"]),
        "bootstrap": "no (sin intervalos: tardaría demasiado)",
        **medida_h1(r["votos"], origen, destino),
        **medida_h7a(r["votos"]),
    }
    # Se guarda en formato largo (una fila por medida) para leerlo fácil.
    pd.Series(resumen, name="valor").rename_axis("medida").to_csv(SALIDA / "resumen.csv")
    # Salida por pantalla.
    print((r["proporciones"] * 100).round(1).to_string())
    print(pd.Series(resumen).to_string())


if __name__ == "__main__":
    main()
