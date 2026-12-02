"""EXPLORATORIO (no pre-registrado): geografía del voto, 2023-2026.

Cambio del porcentaje de voto (sobre votos a candidaturas) de cinco
grupos, municipio a municipio, entre julio de 2023 (definitivos de
Interior, mesas sin CERA) y noviembre de 2026 (provisionales de la web
de Interior):
- PP: en los dos años con UPN en Navarra (2023: PP y UPN por separado;
  2026: la coalición UPN-PP), como en la versión B de
  datos/equivalencias/candidaturas_2023_2026.csv. Así Navarra no
  aparece con un cambio que solo sería de etiqueta.
- PSOE (con PSC y federaciones).
- Vox.
- Izquierda del PSOE: 2023, Sumar; 2026, las agrupaciones 13, 12, 77,
  30 y 27 de la web (las mismas que SUMAR_2023 en
  src/estudio/modelos/h7b.py).
- SALF: agrupación 3; no se presentó en 2023 (su porcentaje de 2023 es 0).

Resume ese cambio, ponderado por el censo, por tramo de tamaño y por
quintil de tres indicadores del Atlas de renta del INE (2023): renta
neta media por hogar, porcentaje de población de 65 y más años y
porcentaje de población española. Hace lo mismo dentro de las siete
ciudades con distritos en la web.

Es un análisis descriptivo de MUNICIPIOS y DISTRITOS. No permite decir
nada sobre personas (falacia ecológica): «Vox sube más en los municipios
con menos renta» no significa «las personas con menos renta votan más a
Vox».

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.exploratorio.geografia_voto
Escribe en datos/procesados/exploratorio/geografia/ y, si están la
cartografía y geopandas, los mapas en informe/figuras/.
Origen de los datos: Ministerio del Interior; INE (ADRH y cartografía
de secciones censales a 1 de enero de 2025).
"""

# zipfile: para abrir el ZIP de la cartografía sin descomprimirlo a mano.
import zipfile
# Path: rutas de ficheros que funcionan igual en Windows y en Linux.
from pathlib import Path

# matplotlib: la librería de gráficos.
import matplotlib

# Sin ventana: matplotlib solo escribe ficheros (igual que en figuras.py).
matplotlib.use("Agg")
# pyplot: la parte de matplotlib que dibuja figuras y ejes.
import matplotlib.pyplot as plt  # noqa: E402
# numpy: cálculo numérico (medias ponderadas, infinito para los tramos).
import numpy as np  # noqa: E402
# pandas: tablas de datos.
import pandas as pd  # noqa: E402
# Colormap a medida y normalización con el 0 en el centro de la escala.
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm  # noqa: E402

# Tabla municipal de participación ya hecha (2023, 2026, ADRH, tramos).
from estudio.exploratorio import participacion_municipal as pm  # noqa: E402
# Estilo común de los gráficos del informe (colores, coma decimal, guardado).
from estudio.graficos import figuras  # noqa: E402
# Lectores de los ficheros de mesa de Interior (2023).
from estudio.leer.interior import leer_candidaturas, leer_mesas, leer_votos  # noqa: E402
# Lectores de los JSON de la web de resultados (2026).
from estudio.leer.provisionales import candidaturas, leer_json  # noqa: E402

# Raíz del proyecto: tres carpetas por encima de este fichero.
RAIZ = Path(__file__).resolve().parents[3]
# Datos de mesa de 2023 (el mismo ZIP que usa participacion_municipal).
ZIP_2023 = pm.ZIP_2023
# Carpeta con los JSON provisionales de 2026.
JSON_2026 = pm.JSON_2026
# Lista de candidaturas de 2026 con su agrupación nacional.
CANDIDATURAS_2026 = JSON_2026 / "candidaturas_getPartidosColorAgrup.json"
# ZIP de la cartografía de secciones censales del INE (1 de enero de 2025).
CARTOGRAFIA_ZIP = RAIZ / "datos" / "originales" / "cartografia" / "seccionado_2025.zip"
# Carpeta donde se extrae el shapefile (datos intermedios, fuera de git).
CARTOGRAFIA_DIR = RAIZ / "datos" / "intermedios" / "cartografia"
# Carpeta de salida de las tablas.
SALIDA = RAIZ / "datos" / "procesados" / "exploratorio" / "geografia"

# Grupos de 2023: código de cabecera nacional del fichero 03 de Interior.
GRUPOS_2023 = {
    # PP y UPN (en 2023, por separado en Navarra).
    "PP": ["000005", "000074"],
    # PSOE con PSC y federaciones (todas tienen cabecera 000002).
    "PSOE": ["000002"],
    # Vox.
    "VOX": ["000006"],
    # Sumar con todas sus marcas territoriales (cabecera 000010).
    "IZQ_PSOE": ["000010"],
    # SALF no se presentó en 2023: lista vacía, su voto de 2023 es 0.
    "SALF": [],
}

# Grupos de 2026: código de agrupación nacional de la web.
GRUPOS_2026 = {
    # PP (7) y la coalición UPN-PP de Navarra (67).
    "PP": ["7", "67"],
    # PSOE con PSC y federaciones.
    "PSOE": ["1"],
    # Vox.
    "VOX": ["6"],
    # Candidaturas que en 2023 iban dentro de Sumar (h7b.SUMAR_2023).
    "IZQ_PSOE": ["13", "12", "77", "30", "27"],
    # Se Acabó La Fiesta.
    "SALF": ["3"],
}

# Nombre de cada grupo en las tablas y gráficos (sin adjetivos).
NOMBRES = {"PP": "PP (con UPN)", "PSOE": "PSOE", "VOX": "Vox",
           "IZQ_PSOE": "Izquierda del PSOE", "SALF": "SALF"}

# Indicadores del ADRH (2023) por los que se hacen quintiles.
INDICADORES = {
    # Columna del ADRH -> nombre corto en el resumen.
    "Renta neta media por hogar": "quintil de renta neta media por hogar (2023)",
    "Porcentaje de población de 65 y más años": "quintil de % de 65 y más años (2023)",
    "Porcentaje de población española": "quintil de % de población española (2023)",
}

# Escala divergente para el mapa de Vox: gris (disminuye), casi blanco (0)
# y el azul único del informe (aumenta). No usa rojo ni verde para no
# confundirse con colores de partidos (figuras.py, criterios).
DIVERGENTE_PARTIDO = LinearSegmentedColormap.from_list(
    "div_partido", ["#5a5a5a", "#f2f2f2", figuras.AZUL])


# ---------------------------------------------------------------------
# 2023: mesas de Interior
# ---------------------------------------------------------------------

def votos_mesa_2023():
    """Votos de 2023 por mesa (sin CERA) y grupo, en formato largo.

    Devuelve una tabla con municipio_ine, distrito (código de 7
    caracteres: municipio + distrito), grupo y votos. El grupo "TOTAL"
    son los votos a todas las candidaturas de la mesa (el denominador).
    """
    # Votos de cada candidatura en cada mesa (fichero 10).
    v = leer_votos(ZIP_2023)
    # Se quita el CERA: no tiene municipio ni distrito de residencia.
    v = v[~v["es_cera"]].copy()
    # Candidaturas (fichero 03) con su cabecera nacional.
    c = leer_candidaturas(ZIP_2023)[["cod_cand", "cabecera_nacional"]]
    # Cada fila de votos recibe la cabecera nacional de su candidatura.
    v = v.merge(c, on="cod_cand", how="left")
    # Código INE del municipio: provincia (2) + municipio (3).
    v["municipio_ine"] = v["provincia"] + v["municipio"]
    # Código del distrito municipal: municipio (5) + distrito (2).
    v["distrito_cod"] = v["municipio_ine"] + v["distrito"]
    # Diccionario cabecera -> grupo, a partir de GRUPOS_2023.
    cabecera_a_grupo = {cab: g for g, cabs in GRUPOS_2023.items() for cab in cabs}
    # Grupo de cada fila; las candidaturas de fuera de los cinco quedan vacías.
    v["grupo"] = v["cabecera_nacional"].map(cabecera_a_grupo)
    # Total de votos a candidaturas por mesa (todas las candidaturas).
    total = v.groupby(["municipio_ine", "distrito_cod"], as_index=False)["votos"].sum()
    # Se marca como grupo "TOTAL".
    total["grupo"] = "TOTAL"
    # Votos de los cinco grupos (las filas sin grupo se descartan aquí).
    grupos = v.dropna(subset=["grupo"]).groupby(
        ["municipio_ine", "distrito_cod", "grupo"], as_index=False)["votos"].sum()
    # Se juntan el total y los grupos en una sola tabla larga.
    return pd.concat([total, grupos], ignore_index=True)


def a_ancho(largo, clave):
    """Pasa la tabla larga (clave, grupo, votos) a una fila por clave con
    una columna de votos por grupo. Los grupos sin votos quedan a 0."""
    # pivot_table suma los votos de cada clave y grupo.
    ancho = largo.pivot_table(index=clave, columns="grupo", values="votos",
                              aggfunc="sum", fill_value=0)
    # Se asegura que estén las cinco columnas y la del total (SALF en 2023).
    ancho = ancho.reindex(columns=["TOTAL", *GRUPOS_2023], fill_value=0)
    # Se pasan a entero y se saca la clave del índice a una columna.
    return ancho.astype(int).reset_index()


def municipios_voto_2023():
    """Votos de 2023 por municipio: TOTAL (a candidaturas) y los cinco grupos."""
    # Tabla larga por mesa, sumada luego por municipio.
    return a_ancho(votos_mesa_2023(), "municipio_ine")


# ---------------------------------------------------------------------
# 2026: JSON de la web de resultados
# ---------------------------------------------------------------------

def codigo_a_grupo_2026():
    """Diccionario código de partido de la web -> grupo (o ausente)."""
    # Tabla de candidaturas de la web: código, siglas, agrupación.
    c = candidaturas(CANDIDATURAS_2026)
    # Diccionario agrupación -> grupo, a partir de GRUPOS_2026.
    agrup_a_grupo = {a: g for g, agrs in GRUPOS_2026.items() for a in agrs}
    # Cada código de partido hereda el grupo de su agrupación.
    return {cod: agrup_a_grupo[a] for cod, a in zip(c["codigo"], c["agrupacion"])
            if a in agrup_a_grupo}


def fila_2026(ambito, cod_grupo):
    """Censo, votantes, votos a candidaturas y votos de los cinco grupos
    de un ámbito (municipio o distrito) del «mapa» de la web."""
    # Bloque de escrutinio del ámbito.
    e = ambito["escrutinio"]
    # Datos generales: se usa siempre la cifra provisional («pro»).
    fila = {"codigo": ambito["codigo"], "nombre": ambito["nombre"],
            "censo": e["censoNocheEscrutado"]["pro"],
            "votantes": e["votosTotales"]["pro"],
            "TOTAL": e["votosPartidos"]["pro"]}
    # Los cinco grupos empiezan en 0.
    for g in GRUPOS_2026:
        # Votos iniciales del grupo.
        fila[g] = 0
    # Se suman los votos de cada partido a su grupo, si lo tiene.
    for p in e["partidos"]:
        # Grupo del partido (None si no es de los cinco).
        g = cod_grupo.get(p["codigo"])
        # Solo se suman los partidos de los cinco grupos.
        if g is not None:
            # Votos provisionales del partido en este ámbito.
            fila[g] += p["votos"]["pro"]
    # Devuelve un diccionario: una fila de la tabla.
    return fila


def municipios_voto_2026():
    """Votos de 2026 por municipio: censo, votantes, TOTAL y cinco grupos."""
    # Diccionario código -> grupo, una sola vez.
    cod_grupo = codigo_a_grupo_2026()
    # Aquí se acumulan las filas.
    filas = []
    # Un fichero por provincia con todos sus municipios en «mapa».
    for ruta in sorted(JSON_2026.glob("provincia_[0-9][0-9]_municipios.json")):
        # Cada municipio del fichero es una fila.
        for m in leer_json(ruta)["mapa"]:
            # Se añade la fila del municipio.
            filas.append(fila_2026(m, cod_grupo))
    # Tabla con el código del municipio como municipio_ine.
    return pd.DataFrame(filas).rename(columns={"codigo": "municipio_ine"})


# ---------------------------------------------------------------------
# Tabla municipal
# ---------------------------------------------------------------------

def porcentajes(t, sufijo):
    """Añade el porcentaje de cada grupo sobre votos a candidaturas."""
    # Un porcentaje por grupo.
    for g in GRUPOS_2023:
        # Votos del grupo entre votos a candidaturas, por 100.
        t[f"pct_{g}_{sufijo}"] = 100 * t[f"{g}_{sufijo}"] / t[f"TOTAL_{sufijo}"]
    # Devuelve la misma tabla, con las columnas nuevas.
    return t


def tabla():
    """Una fila por municipio: participación (de participacion_municipal),
    indicadores del ADRH, tramo, y votos y porcentajes de los cinco grupos
    en 2023 y 2026, con el cambio en puntos."""
    # Tabla de participación ya validada (quita municipios sin escrutar).
    t = pm.tabla()
    # Votos de 2023, con sufijo _2023 en cada columna.
    a = municipios_voto_2023().set_index("municipio_ine").add_suffix("_2023").reset_index()
    # Votos de 2026 (sin censo ni votantes: ya están en t).
    b = municipios_voto_2026().drop(columns=["censo", "votantes"])
    # Sufijo _2026 en las columnas de votos.
    b = b.set_index(["municipio_ine", "nombre"]).add_suffix("_2026").reset_index()
    # Se juntan las tres tablas por el código del municipio.
    t = t.merge(a, on="municipio_ine", how="left").merge(b, on="municipio_ine", how="left")
    # Porcentajes de cada año.
    t = porcentajes(porcentajes(t, "2023"), "2026")
    # Cambio de cada grupo en puntos porcentuales.
    for g in GRUPOS_2023:
        # 2026 menos 2023.
        t[f"cambio_{g}"] = t[f"pct_{g}_2026"] - t[f"pct_{g}_2023"]
    # Devuelve la tabla completa.
    return t


def fila_resumen(d, agrupacion, grupo):
    """Medias ponderadas por censo de un grupo de municipios o distritos."""
    # Datos de identificación del grupo.
    fila = {"agrupacion": agrupacion, "grupo": grupo, "unidades": len(d),
            "censo_2026": int(d["censo_2026"].sum()),
            "cambio_participacion": pm.media_ponderada(d, "cambio_puntos")}
    # Porcentaje de 2026 y cambio de cada grupo de voto.
    for g in GRUPOS_2023:
        # Porcentaje medio de 2026, ponderado por censo.
        fila[f"pct_{g}_2026"] = pm.media_ponderada(d, f"pct_{g}_2026")
        # Cambio medio 2023-2026, ponderado por censo.
        fila[f"cambio_{g}"] = pm.media_ponderada(d, f"cambio_{g}")
    # Devuelve la fila como diccionario.
    return fila


def resumen(t):
    """Medias ponderadas por censo por tramo de tamaño y por quintil de
    cada indicador del ADRH (1 = la quinta parte de municipios con el
    valor más bajo)."""
    # Aquí se acumulan las filas del resumen.
    filas = []
    # Total de los municipios emparejados (referencia).
    filas.append(fila_resumen(t, "total", "todos"))
    # Por tramo de tamaño (censo de 2026).
    for tramo, d in t.groupby("tramo", observed=True):
        # Una fila por tramo.
        filas.append(fila_resumen(d, "tamaño", str(tramo)))
    # Por quintil de cada indicador.
    for columna, nombre in INDICADORES.items():
        # Solo municipios con dato del indicador (el ADRH no cubre todos).
        d = t.dropna(subset=[columna]).copy()
        # Quintiles entre municipios: cada uno con la quinta parte de ellos.
        d["quintil"] = pd.qcut(d[columna], 5, labels=[1, 2, 3, 4, 5])
        # Una fila por quintil.
        for q, dq in d.groupby("quintil", observed=True):
            # Se guarda también el rango del indicador en ese quintil.
            fila = fila_resumen(dq, nombre, str(q))
            # Valor mínimo del indicador en el quintil.
            fila["indicador_min"] = dq[columna].min()
            # Valor máximo del indicador en el quintil.
            fila["indicador_max"] = dq[columna].max()
            # Se añade la fila.
            filas.append(fila)
    # Tabla del resumen.
    return pd.DataFrame(filas)


# ---------------------------------------------------------------------
# Distritos de las siete ciudades
# ---------------------------------------------------------------------

def distritos_2026():
    """Una fila por distrito de las ciudades con distritos en la web."""
    # Diccionario código -> grupo.
    cod_grupo = codigo_a_grupo_2026()
    # Aquí se acumulan las filas.
    filas = []
    # Un fichero por ciudad: municipio_XXXXX_distritos.json.
    for ruta in sorted(JSON_2026.glob("municipio_[0-9]*_distritos.json")):
        # Datos de la ciudad (scope) y de sus distritos (mapa).
        datos = leer_json(ruta)
        # Cada distrito es una fila.
        for d in datos["mapa"]:
            # Fila con los votos del distrito.
            fila = fila_2026(d, cod_grupo)
            # Código y nombre de la ciudad.
            fila["municipio_ine"] = datos["scope"]["codigo"]
            # Nombre de la ciudad.
            fila["ciudad"] = datos["scope"]["nombre"]
            # Se añade la fila.
            filas.append(fila)
    # Tabla: el código del distrito tiene 7 caracteres (municipio + distrito).
    return pd.DataFrame(filas).rename(columns={"codigo": "distrito_cod"})


def distritos_2023(ciudades):
    """Censo, votantes y votos por grupo de 2023 en los distritos de las
    ciudades dadas, desde las mesas (distrito municipal del fichero 09)."""
    # Mesas de 2023 (sin CERA) de esas ciudades.
    m = leer_mesas(ZIP_2023)
    # Se quita el CERA.
    m = m[~m["es_cera"]].copy()
    # Código del municipio.
    m["municipio_ine"] = m["provincia"] + m["municipio"]
    # Solo las ciudades con distritos en la web.
    m = m[m["municipio_ine"].isin(ciudades)].copy()
    # Código del distrito: municipio + distrito.
    m["distrito_cod"] = m["municipio_ine"] + m["distrito"]
    # Votantes = blanco + nulos + candidaturas (como en participacion_municipal).
    m["votantes"] = m["votos_blanco"] + m["votos_nulos"] + m["votos_candidaturas"]
    # Censo del escrutinio de cada mesa.
    m["censo"] = m["censo_escrutinio"]
    # Censo y votantes por distrito.
    gen = m.groupby("distrito_cod", as_index=False)[["censo", "votantes"]].sum()
    # Votos por grupo y distrito, de las mesas de esas ciudades.
    v = votos_mesa_2023()
    # Solo esas ciudades.
    v = v[v["municipio_ine"].isin(ciudades)]
    # Una fila por distrito con una columna por grupo.
    ancho = a_ancho(v, "distrito_cod")
    # Se juntan censo, votantes y votos.
    return gen.merge(ancho, on="distrito_cod", how="outer")


def tabla_distritos():
    """Participación y voto por grupo en los distritos, 2026 y, si los
    códigos de distrito de las mesas de 2023 coinciden con los de la web,
    también 2023 y el cambio. Devuelve (tabla, coinciden)."""
    # Distritos de 2026.
    b = distritos_2026()
    # Participación de 2026 sobre el censo de la noche escrutado.
    b["participacion_2026"] = 100 * b["votantes"] / b["censo"]
    # Distritos de 2023 de las mismas ciudades.
    a = distritos_2023(b["municipio_ine"].unique())
    # ¿Tienen las dos tablas exactamente los mismos códigos de distrito?
    coinciden = set(a["distrito_cod"]) == set(b["distrito_cod"])
    # Columnas de 2026 con sufijo.
    b = b.rename(columns={c: f"{c}_2026" for c in ["censo", "votantes", "TOTAL", *GRUPOS_2026]})
    # Porcentajes de 2026.
    b = porcentajes(b, "2026")
    # Si los códigos no coinciden, solo se devuelve 2026.
    if not coinciden:
        # Tabla de 2026 y la marca de que no coinciden.
        return b, False
    # Columnas de 2023 con sufijo.
    a = a.rename(columns={c: f"{c}_2023" for c in ["censo", "votantes", "TOTAL", *GRUPOS_2023]})
    # Se juntan los dos años por el código de distrito.
    t = b.merge(a, on="distrito_cod", how="left")
    # Participación de 2023.
    t["participacion_2023"] = 100 * t["votantes_2023"] / t["censo_2023"]
    # Cambio de participación en puntos.
    t["cambio_puntos"] = t["participacion_2026"] - t["participacion_2023"]
    # Porcentajes de 2023.
    t = porcentajes(t, "2023")
    # Cambio de cada grupo.
    for g in GRUPOS_2023:
        # 2026 menos 2023, en puntos.
        t[f"cambio_{g}"] = t[f"pct_{g}_2026"] - t[f"pct_{g}_2023"]
    # Tabla completa y la marca de que coinciden.
    return t, True


def distritos_con_renta(t):
    """Añade a la tabla de distritos la renta neta media por hogar del
    ADRH (2023), filas de distrito, para el resumen por quintil."""
    # Se leen todas las filas del ADRH de renta, como texto.
    d = pd.read_csv(pm.ADRH_RENTA, sep=";", dtype=str, encoding="utf-8-sig")
    # Nombres de columna normalizados (igual que en participacion_municipal.adrh).
    d.columns = ["municipio", "distrito", "seccion", "indicador", "periodo", "valor"]
    # Filas de distrito (sin sección), de 2023, del indicador de renta por hogar.
    d = d[d["distrito"].notna() & d["seccion"].isna() & (d["periodo"] == "2023")
          & (d["indicador"] == "Renta neta media por hogar")].copy()
    # "17.698" -> 17698 (punto de millar fuera, coma decimal a punto).
    d["renta_hogar_2023"] = pd.to_numeric(d["valor"].str.replace(".", "", regex=False)
                                          .str.replace(",", ".", regex=False), errors="coerce")
    # Código del distrito: los 7 primeros caracteres ("2807901 Madrid distrito 01").
    d["distrito_cod"] = d["distrito"].str[:7]
    # Se añade la renta a la tabla de distritos.
    return t.merge(d[["distrito_cod", "renta_hogar_2023"]], on="distrito_cod", how="left")


def resumen_distritos(t):
    """Medias ponderadas por censo por ciudad y por quintil de renta de
    los distritos (quintiles calculados entre todos los distritos de las
    siete ciudades)."""
    # Aquí se acumulan las filas.
    filas = []
    # Copia de la tabla (pondera por censo_2026, como en municipios).
    d = t.copy()
    # Por ciudad.
    for ciudad, dc in d.groupby("ciudad"):
        # Una fila por ciudad.
        filas.append(fila_resumen(dc, "ciudad", ciudad))
    # Distritos con dato de renta.
    con = d.dropna(subset=["renta_hogar_2023"]).copy()
    # Quintiles de renta entre distritos.
    con["quintil"] = pd.qcut(con["renta_hogar_2023"], 5, labels=[1, 2, 3, 4, 5])
    # Una fila por quintil.
    for q, dq in con.groupby("quintil", observed=True):
        # Fila con las medias del quintil.
        filas.append(fila_resumen(dq, "quintil de renta por hogar del distrito (2023)", str(q)))
    # Tabla del resumen de distritos.
    return pd.DataFrame(filas)


# ---------------------------------------------------------------------
# Mapas y gráficos
# ---------------------------------------------------------------------

def contornos_municipales():
    """Contornos municipales (unión de las secciones censales de cada
    municipio) de la cartografía del INE de 2025, o None si falta la
    cartografía o geopandas."""
    # Sin el ZIP de la cartografía no hay mapas.
    if not CARTOGRAFIA_ZIP.exists():
        # Se avisa y se devuelve None.
        print("Falta la cartografía:", CARTOGRAFIA_ZIP)
        # Sin contornos.
        return None
    # geopandas se importa aquí: si no está instalado, no hay mapas.
    try:
        # geopandas: tablas de pandas con una columna de geometría.
        import geopandas as gpd
    # Si falla la importación, se sigue sin mapas.
    except ImportError:
        # Aviso.
        print("geopandas no está instalado: no se hacen mapas")
        # Sin contornos.
        return None
    # Ruta del shapefile extraído.
    shp = CARTOGRAFIA_DIR / "secciones_2025.shp"
    # Se extrae solo la primera vez.
    if not shp.exists():
        # Se crea la carpeta de destino.
        CARTOGRAFIA_DIR.mkdir(parents=True, exist_ok=True)
        # El nombre de la carpeta del ZIP lleva «ñ» y GDAL no lo abre
        # directamente: se extraen los ficheros con nombres sencillos.
        with zipfile.ZipFile(CARTOGRAFIA_ZIP) as z:
            # Se recorren los ficheros del ZIP.
            for nombre in z.namelist():
                # Extensión del fichero, en minúsculas.
                ext = Path(nombre).suffix.lower()
                # Solo los ficheros que forman el shapefile.
                if ext in (".shp", ".shx", ".dbf", ".prj", ".cpg"):
                    # Se escribe con el nombre secciones_2025.<ext>.
                    (CARTOGRAFIA_DIR / f"secciones_2025{ext}").write_bytes(z.read(nombre))
    # Se leen solo las columnas necesarias (código de municipio y provincia).
    secciones = gpd.read_file(shp, columns=["CUMUN", "CPRO"])
    # Unión de las secciones de cada municipio (dissolve).
    muni = secciones.dissolve(by="CUMUN", as_index=False)
    # Se simplifica el contorno (tolerancia de 250 m) para dibujar más rápido.
    muni["geometry"] = muni.geometry.simplify(250)
    # Se renombra la columna del código para unir con la tabla.
    return muni.rename(columns={"CUMUN": "municipio_ine"})


def mover_canarias(g):
    """Desplaza Canarias (provincias 35 y 38) junto a la península para
    que el mapa no tenga un gran hueco de mar (recuadro habitual)."""
    # Copia para no modificar el original.
    g = g.copy()
    # Filas de las dos provincias canarias.
    es_canarias = g["CPRO"].isin(["35", "38"])
    # Se trasladan 550 km al este y 650 km al norte (en metros).
    g.loc[es_canarias, "geometry"] = g.loc[es_canarias].geometry.translate(550000, 650000)
    # Devuelve la tabla con Canarias desplazada.
    return g


def mapa(g, columna, titulo_escala, nombre, cmap, limite):
    """Mapa de coropletas de una columna, con la escala centrada en 0."""
    # Figura y ejes.
    fig, ax = plt.subplots(figsize=(7.2, 6.0))
    # Normalización: -limite (color de un extremo), 0 (centro), +limite.
    norma = TwoSlopeNorm(vmin=-limite, vcenter=0, vmax=limite)
    # Municipios sin dato (sin emparejar): gris claro de fondo.
    g[g[columna].isna()].plot(ax=ax, color="#dddddd", linewidth=0)
    # Municipios con dato, coloreados por la columna.
    g[g[columna].notna()].plot(ax=ax, column=columna, cmap=cmap, norm=norma, linewidth=0)
    # Límites del recuadro de Canarias (ya desplazada).
    caja = g[g["CPRO"].isin(["35", "38"])].total_bounds
    # Rectángulo fino alrededor de Canarias.
    ax.add_patch(plt.Rectangle((caja[0] - 20000, caja[1] - 20000), caja[2] - caja[0] + 40000,
                               caja[3] - caja[1] + 40000, fill=False, edgecolor="#bbbbbb",
                               linewidth=0.6))
    # Sin ejes: en un mapa no aportan.
    ax.set_axis_off()
    # Misma escala en los dos ejes (no deforma el mapa).
    ax.set_aspect("equal")
    # Barra de colores con la misma normalización.
    sm = plt.cm.ScalarMappable(norm=norma, cmap=cmap)
    # Barra horizontal debajo del mapa.
    barra = fig.colorbar(sm, ax=ax, orientation="horizontal", fraction=0.04, pad=0.02, shrink=0.6)
    # Texto de la barra.
    barra.set_label(titulo_escala)
    # Marcas de la barra con coma decimal.
    marcas = np.linspace(-limite, limite, 5)
    # Se ponen las marcas.
    barra.set_ticks(marcas)
    # Etiquetas con signo y coma decimal.
    barra.set_ticklabels([("+" if x > 0 else "") + figuras.coma(x) for x in marcas])
    # Se guarda con el formato común del informe.
    figuras._guardar(fig, nombre)


def mapas(t):
    """Mapa del cambio de participación y mapa del cambio de Vox. Devuelve
    el número de municipios de la tabla sin contorno (o None sin mapas)."""
    # Contornos municipales (o None).
    g = contornos_municipales()
    # Sin contornos no se dibujan mapas.
    if g is None:
        # None indica que no se han hecho mapas.
        return None
    # Se unen los contornos con la tabla por el código del municipio.
    g = g.merge(t[["municipio_ine", "cambio_puntos", "cambio_VOX"]], on="municipio_ine", how="left")
    # Municipios de la tabla que no tienen contorno de 2025.
    sin_contorno = len(set(t["municipio_ine"]) - set(g["municipio_ine"]))
    # Canarias, junto a la península.
    g = mover_canarias(g)
    # Límite de la escala: percentil 98 del valor absoluto (los extremos se
    # saturan, para que unos pocos municipios pequeños no aplanen el mapa).
    lim_p = float(np.nanpercentile(t["cambio_puntos"].abs(), 98))
    # Mapa de participación con la escala divergente de figuras.py
    # (no se colorea ningún partido).
    mapa(g, "cambio_puntos", "Cambio de participación sobre el censo, 2023-2026 (puntos)",
         "geografia_cambio_participacion.png", figuras.DIVERGENTE, round(lim_p))
    # Límite de la escala para Vox, con el mismo criterio.
    lim_v = float(np.nanpercentile(t["cambio_VOX"].abs(), 98))
    # Mapa del cambio de Vox con la escala gris-azul (sin colores de partido).
    mapa(g, "cambio_VOX", "Cambio del porcentaje de Vox, 2023-2026 (puntos)",
         "geografia_cambio_vox.png", DIVERGENTE_PARTIDO, round(lim_v))
    # Devuelve cuántos municipios no tenían contorno.
    return sin_contorno


def dispersion_renta(t):
    """Cambio de participación frente a la renta neta media por hogar,
    un punto por municipio con tamaño según el censo."""
    # Solo municipios con dato de renta.
    d = t.dropna(subset=["Renta neta media por hogar"])
    # Figura y ejes.
    fig, ax = plt.subplots(figsize=(6.2, 3.8))
    # Rejilla por debajo de los puntos.
    ax.set_axisbelow(True)
    # Puntos: área proporcional a la raíz del censo (para que se vean todos).
    ax.scatter(d["Renta neta media por hogar"] / 1000, d["cambio_puntos"],
               s=np.sqrt(d["censo_2026"]) / 8, color=figuras.AZUL, alpha=0.25, linewidth=0)
    # Línea del 0 (sin cambio).
    ax.axhline(0, color="#999999", linewidth=0.8)
    # Medias ponderadas por quintil de renta (los mismos quintiles del resumen).
    d = d.copy()
    # Quintil de renta de cada municipio.
    d["quintil"] = pd.qcut(d["Renta neta media por hogar"], 5, labels=False)
    # Media ponderada de renta y de cambio de cada quintil.
    medias = d.groupby("quintil").apply(lambda x: pd.Series({
        # Renta media del quintil, ponderada por censo, en miles de euros.
        "renta": np.average(x["Renta neta media por hogar"], weights=x["censo_2026"]) / 1000,
        # Cambio medio del quintil, ponderado por censo.
        "cambio": np.average(x["cambio_puntos"], weights=x["censo_2026"])}))
    # Las medias por quintil, como puntos oscuros unidos por una línea.
    ax.plot(medias["renta"], medias["cambio"], color=figuras.TEXTO, marker="o", markersize=4,
            linewidth=1, label="Media por quintil de renta (ponderada por censo)")
    # Etiqueta del eje x.
    ax.set_xlabel("Renta neta media por hogar, 2023 (miles de euros)")
    # Etiqueta del eje y.
    ax.set_ylabel("Cambio de participación (puntos)")
    # Límites del eje y: percentiles 0,5 y 99,5 (los extremos quedan fuera).
    ax.set_ylim(np.percentile(t["cambio_puntos"], 0.5), np.percentile(t["cambio_puntos"], 99.5))
    # Rejilla horizontal discreta.
    ax.grid(axis="y", color="#eeeeee", linewidth=0.8)
    # Leyenda sin marco.
    ax.legend(frameon=False, fontsize=8, loc="lower right")
    # Se guarda.
    figuras._guardar(fig, "geografia_participacion_renta.png")


def barras_tramo(r):
    """Cambio de cada grupo por tramo de tamaño (alternativa al mapa
    para leer las cifras): una fila de barras por grupo."""
    # Filas del resumen por tramo de tamaño.
    d = r[r["agrupacion"] == "tamaño"]
    # Una columna de gráficos por grupo de voto, más la participación.
    columnas = ["cambio_participacion", *[f"cambio_{g}" for g in GRUPOS_2023]]
    # Títulos de cada panel.
    titulos = ["Participación", *[NOMBRES[g] for g in GRUPOS_2023]]
    # Figura con seis paneles en fila que comparten los dos ejes (la misma
    # escala en todos, para que las longitudes sean comparables).
    fig, ejes = plt.subplots(1, len(columnas), figsize=(9.5, 2.8), sharey=True, sharex=True)
    # Posiciones de las barras.
    y = np.arange(len(d))
    # Un panel por columna.
    for ax, col, titulo in zip(ejes, columnas, titulos):
        # Rejilla por debajo.
        ax.set_axisbelow(True)
        # Barras horizontales en el tono único del informe.
        ax.barh(y, d[col], color=figuras.AZUL, height=0.6)
        # Línea del 0.
        ax.axvline(0, color="#999999", linewidth=0.8)
        # Título del panel.
        ax.set_title(titulo, fontsize=9)
        # Rejilla vertical discreta.
        ax.grid(axis="x", color="#eeeeee", linewidth=0.8)
    # Etiquetas de los tramos en el primer panel.
    ejes[0].set_yticks(y)
    # Texto de los tramos (censo de 2026).
    ejes[0].set_yticklabels(d["grupo"])
    # Texto común del eje x.
    fig.supxlabel("Cambio 2023-2026 en puntos (media ponderada por censo)", fontsize=9, y=-0.04)
    # Se guarda.
    figuras._guardar(fig, "geografia_cambio_por_tramo.png")


def main():
    # Se crea la carpeta de salida.
    SALIDA.mkdir(parents=True, exist_ok=True)
    # Tabla municipal.
    t = tabla()
    # Resumen por tramo y quintiles.
    r = resumen(t)
    # Tabla de distritos y si los códigos de 2023 coinciden.
    td, coinciden = tabla_distritos()
    # Renta de los distritos (ADRH, filas de distrito).
    td = distritos_con_renta(td)
    # Se guardan las tablas.
    t.to_csv(SALIDA / "municipios.csv", index=False)
    # Resumen municipal.
    r.to_csv(SALIDA / "resumen.csv", index=False)
    # Tabla de distritos.
    td.to_csv(SALIDA / "distritos.csv", index=False)
    # Resumen de distritos solo si hay 2023 (el cambio necesita los dos años).
    if coinciden:
        # Resumen por ciudad y quintil de renta del distrito.
        rd = resumen_distritos(td)
        # Se guarda.
        rd.to_csv(SALIDA / "resumen_distritos.csv", index=False)
    # Gráficos sin mapa: dispersión y barras.
    dispersion_renta(t)
    # Barras por tramo.
    barras_tramo(r)
    # Mapas (si hay cartografía y geopandas).
    sin_contorno = mapas(t)
    # Mensajes de control.
    print("municipios emparejados:", len(t))
    # ¿Coinciden los distritos de 2023 y 2026?
    print("distritos de 2023 y 2026 con los mismos códigos:", coinciden)
    # Municipios sin contorno en la cartografía de 2025.
    print("municipios sin contorno de 2025:", sin_contorno)
    # Resumen en pantalla, redondeado.
    print(r.round(2).to_string(index=False))
    # Resumen de distritos en pantalla.
    if coinciden:
        # Se imprime redondeado.
        print(rd.round(2).to_string(index=False))


# Solo se ejecuta main() cuando se lanza el fichero como programa.
if __name__ == "__main__":
    # Punto de entrada.
    main()
