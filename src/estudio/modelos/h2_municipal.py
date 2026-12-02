"""H2, SENSIBILIDAD por municipio (prevista en el pre-registro).

Pre-registro (H2): «La participación subió más en las secciones con más
población de 18 a 34 años, con la participación de 2023 controlada».
El modelo principal es por sección y con los resultados definitivos.
El pre-registro prevé como sensibilidad «la misma regresión […] con
datos por municipio». Este módulo hace esa sensibilidad con los
resultados PROVISIONALES de 2026, así que su resultado es una
SENSIBILIDAD PROVISIONAL: no es el veredicto de H2.

Modelo: regresión lineal por mínimos cuadrados ponderados (WLS), con el
censo de 2026 como peso y errores típicos agrupados por provincia.
- Variable dependiente: cambio de participación sobre el censo de
  residentes, en puntos, 2023 -> 2026 (participacion_municipal.tabla()).
- Variable de interés: porcentaje de población de 18 a 34 años (INE,
  Censo anual de población, 1 de enero de 2026). La tabla municipal del
  INE da la edad en grupos de cinco años; 18-34 se estima como
  20-34 + 2/5 de 15-19. Sensibilidad: el grupo exacto de 20 a 34.
- Controles: participación de 2023, renta neta media por hogar (ADRH,
  2023, en miles de euros) y tramo de tamaño del municipio (variables
  ficticias; referencia: menos de 1.000 electores).
- Efecto: cambio de participación, en puntos, por cada 10 puntos más de
  población de 18 a 34 años, con su intervalo al 95 %.
- Regla de H2: apoya si el efecto es al menos 0,5 con el intervalo entero
  por encima de 0; refuta si el intervalo entero está por debajo de 0,5;
  si no, no concluyente.

Es un análisis de MUNICIPIOS: un efecto positivo dice que la
participación subió más en los municipios con más población joven, no
que los jóvenes votaran más (falacia ecológica).

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.modelos.h2_municipal
Escribe datos/procesados/h2/municipal.csv y municipal_datos.csv.
Origen de los datos: Ministerio del Interior; INE (Censo anual de
población 2026; ADRH).
"""

# json: para leer las respuestas de la API del INE.
import json
# Path: rutas de ficheros.
from pathlib import Path

# pandas: tablas de datos.
import pandas as pd

# Tabla municipal de participación 2023-2026, con ADRH y tramos.
from estudio.exploratorio import participacion_municipal as pm

# Raíz del proyecto.
RAIZ = Path(__file__).resolve().parents[3]
# Carpeta con los JSON del Censo anual por municipio y edad.
PADRON = RAIZ / "datos" / "originales" / "ine" / "padron_municipal_edad"
# Carpeta de salida.
SALIDA = RAIZ / "datos" / "procesados" / "h2"

# Códigos de edad del INE -> nombre de columna.
EDADES = {"Y15T19": "pob_15_19", "Y20T24": "pob_20_24",
          "Y25T29": "pob_25_29", "Y30T34": "pob_30_34"}

# Etiqueta que acompaña a todos los resultados de este módulo.
ETIQUETA = ("SENSIBILIDAD provisional (municipios; resultados provisionales de 2026). "
            "El veredicto de H2 es por sección con los definitivos.")


# ---------------------------------------------------------------------
# Población por edad (INE, Censo anual de población, 1-1-2026)
# ---------------------------------------------------------------------

def leer_padron(carpeta=PADRON):
    """Población de cada municipio en 2026: total y grupos de 15-19,
    20-24, 25-29 y 30-34 años. Devuelve una fila por municipio.

    Lee todos los censo_anual_*.json de la carpeta y se queda con las
    series de municipio (las de provincia y sección se descartan).
    """
    # Aquí se acumulan las filas (municipio, columna, valor).
    filas = []
    # Un fichero por provincia (o por provincia y edad en las tres grandes).
    for ruta in sorted(Path(carpeta).glob("censo_anual_*.json")):
        # Cada fichero es una lista de series.
        series = json.loads(ruta.read_text(encoding="utf-8"))
        # Se recorre cada serie.
        for s in series:
            # Metadatos de la serie, por nombre de variable.
            meta = {m["T3_Variable"]: m for m in s["MetaData"]}
            # Solo series de municipio: con municipio y sin sección.
            if "Municipios" not in meta or "Secciones" in meta:
                # Se salta la serie.
                continue
            # Grupo de edad: código (Y15T19...) o, si es el total, "TOTAL".
            edad = meta["Grupos de edad"]["Codigo"] if "Grupos de edad" in meta else "TOTAL"
            # Columna de destino.
            columna = EDADES.get(edad, "pob_total" if edad == "TOTAL" else None)
            # Otras edades no interesan (no deberían venir, por el filtro).
            if columna is None:
                # Se salta.
                continue
            # Valor del único periodo pedido (2026). Puede venir vacío (None).
            valor = s["Data"][0]["Valor"] if s["Data"] else None
            # Se guarda la fila.
            filas.append({"municipio_ine": meta["Municipios"]["Codigo"],
                          "columna": columna, "valor": valor})
    # Tabla larga.
    largo = pd.DataFrame(filas)
    # Una fila por municipio y una columna por grupo de edad.
    return largo.pivot_table(index="municipio_ine", columns="columna", values="valor",
                             aggfunc="first").reset_index()


def totales_provincia(carpeta=PADRON):
    """Población total de cada provincia en 2026 según las series de
    provincia de los mismos ficheros (para comprobar las sumas)."""
    # Diccionario provincia -> población.
    totales = {}
    # Se recorren los ficheros.
    for ruta in sorted(Path(carpeta).glob("censo_anual_*.json")):
        # Series del fichero.
        for s in json.loads(ruta.read_text(encoding="utf-8")):
            # Metadatos por variable.
            meta = {m["T3_Variable"]: m for m in s["MetaData"]}
            # Serie de provincia (sin municipio) y de todas las edades.
            if "Provincias" in meta and "Municipios" not in meta and "Totales de edad" in meta:
                # Población total de la provincia.
                totales[meta["Provincias"]["Codigo"]] = s["Data"][0]["Valor"]
    # Serie de pandas con el código de provincia como índice.
    return pd.Series(totales)


def porcentajes_edad(p):
    """Añade el porcentaje de 18 a 34 años (estimado) y el de 20 a 34."""
    # 20 a 34 años: suma exacta de tres grupos quinquenales.
    p["pob_20_34"] = p["pob_20_24"] + p["pob_25_29"] + p["pob_30_34"]
    # 18 y 19 años: dos de las cinco edades del grupo de 15 a 19.
    p["pob_18_34"] = p["pob_20_34"] + 0.4 * p["pob_15_19"]
    # Porcentaje sobre la población total del municipio.
    p["pct_18_34"] = 100 * p["pob_18_34"] / p["pob_total"]
    # Porcentaje exacto de 20 a 34.
    p["pct_20_34"] = 100 * p["pob_20_34"] / p["pob_total"]
    # Devuelve la tabla con las columnas nuevas.
    return p


# ---------------------------------------------------------------------
# Datos del modelo
# ---------------------------------------------------------------------

def datos():
    """Una fila por municipio con todo lo que necesita el modelo."""
    # Participación 2023 y 2026, ADRH y tramo.
    t = pm.tabla()
    # Población por edad de 2026, con los porcentajes.
    p = porcentajes_edad(leer_padron())
    # Se unen por el código del municipio.
    d = t.merge(p, on="municipio_ine", how="left")
    # Provincia: los dos primeros caracteres del código (para agrupar errores).
    d["provincia"] = d["municipio_ine"].str[:2]
    # Renta en miles de euros (el coeficiente se lee mejor).
    d["renta_miles"] = d["Renta neta media por hogar"] / 1000
    # Devuelve la tabla.
    return d


# ---------------------------------------------------------------------
# Modelo
# ---------------------------------------------------------------------

def ajustar(d, variable="pct_18_34", y="cambio_puntos", peso="censo_2026",
            controles=("participacion_2023", "renta_miles"), tramo="tramo",
            grupos="provincia"):
    """Regresión lineal ponderada con errores agrupados.

    d: tabla con la variable dependiente, la de interés, los controles,
    el tramo (categórico), el peso y el grupo de los errores.
    Devuelve (resultado de statsmodels, número de filas usadas, número
    de grupos de los errores).
    """
    # statsmodels: librería de modelos estadísticos. Se importan solo la
    # regresión WLS y add_constant (statsmodels.api carga también series
    # temporales, que avisan de funciones antiguas de pandas).
    from statsmodels.regression.linear_model import WLS
    # add_constant: añade la columna de unos de la constante.
    from statsmodels.tools.tools import add_constant
    # Columnas que se usan; las filas con algún dato vacío se quitan.
    columnas = [y, variable, *controles, peso, grupos] + ([tramo] if tramo else [])
    # Copia sin filas incompletas.
    d = d.dropna(subset=columnas).copy()
    # Matriz de variables explicativas: la de interés y los controles.
    X = d[[variable, *controles]].astype(float)
    # Variables ficticias de tramo (la primera categoría es la referencia).
    if tramo:
        # Tramo como categoría ordenada (en la tabla real ya lo es, de menor
        # a mayor tamaño); se quitan las categorías sin municipios.
        categorias = pd.Categorical(d[tramo]).remove_unused_categories()
        # get_dummies crea una columna 0/1 por tramo; drop_first quita la
        # primera categoría, que es la referencia (el tramo más pequeño).
        ficticias = pd.get_dummies(categorias, prefix="tramo", drop_first=True)
        # Mismo índice que la tabla, para poder juntarlas.
        ficticias.index = d.index
        # Se añaden a la matriz como números.
        X = pd.concat([X, ficticias.astype(float)], axis=1)
    # Constante (ordenada en el origen).
    X = add_constant(X)
    # Modelo de mínimos cuadrados ponderados: cada municipio pesa su censo.
    modelo = WLS(d[y].astype(float), X, weights=d[peso].astype(float))
    # Errores típicos agrupados por provincia; use_t: distribución t con
    # (número de provincias - 1) grados de libertad para el intervalo.
    res = modelo.fit(cov_type="cluster", cov_kwds={"groups": d[grupos]}, use_t=True)
    # Resultado, número de municipios usados y número de provincias.
    return res, len(d), d[grupos].nunique()


def veredicto(efecto, ic_inf, ic_sup):
    """Regla de H2 del pre-registro (en puntos por 10 puntos de 18-34)."""
    # Apoya: efecto de al menos 0,5 e intervalo entero por encima de 0.
    if efecto >= 0.5 and ic_inf > 0:
        # Devuelve el veredicto.
        return "apoya"
    # Refuta: intervalo entero por debajo de 0,5.
    if ic_sup < 0.5:
        # Devuelve el veredicto.
        return "refuta"
    # Cualquier otro caso.
    return "no concluyente"


def fila_resultado(res, n, grupos, variable, especificacion):
    """Fila de la tabla de resultados para la variable de interés."""
    # Coeficiente por punto de la variable de interés.
    coef = res.params[variable]
    # Intervalo de confianza al 95 % del coeficiente.
    ic = res.conf_int(alpha=0.05).loc[variable]
    # Efecto por cada 10 puntos (multiplicar por 10 el coeficiente y el intervalo).
    efecto, inf, sup = 10 * coef, 10 * ic[0], 10 * ic[1]
    # Diccionario con la fila.
    return {"especificacion": especificacion, "variable": variable,
            "coeficiente": coef, "error_tipico": res.bse[variable],
            "efecto_10_puntos": efecto, "ic95_inf": inf, "ic95_sup": sup,
            "p_valor": res.pvalues[variable], "municipios": n, "provincias": grupos,
            "r2": res.rsquared, "veredicto_regla_h2": veredicto(efecto, inf, sup),
            "etiqueta": ETIQUETA}


def resultados(d):
    """Modelo principal (18-34 estimado) y sensibilidad con 20-34 exacto."""
    # Aquí se acumulan las filas.
    filas = []
    # Las dos especificaciones: variable de interés y nombre.
    for variable, nombre in [("pct_18_34", "principal: % 18-34 (20-34 + 2/5 de 15-19)"),
                             ("pct_20_34", "sensibilidad: % 20-34 (exacto)")]:
        # Ajuste del modelo.
        res, n, grupos = ajustar(d, variable)
        # Se añade la fila de resultados.
        filas.append(fila_resultado(res, n, grupos, variable, nombre))
    # Tabla de resultados.
    return pd.DataFrame(filas)


def main():
    # Se crea la carpeta de salida.
    SALIDA.mkdir(parents=True, exist_ok=True)
    # Datos del modelo.
    d = datos()
    # Resultados.
    r = resultados(d)
    # Se guardan los resultados.
    r.to_csv(SALIDA / "municipal.csv", index=False)
    # Se guardan los datos usados (para poder repetir el modelo).
    d.to_csv(SALIDA / "municipal_datos.csv", index=False)
    # Municipios sin dato de edad o de renta (no entran en el modelo).
    print("municipios en la tabla:", len(d))
    # Sin dato de edad.
    print("sin dato de edad:", int(d["pct_18_34"].isna().sum()))
    # Sin dato de renta.
    print("sin dato de renta:", int(d["renta_miles"].isna().sum()))
    # Resultados en pantalla.
    print(r.drop(columns="etiqueta").round(3).to_string(index=False))
    # Modelo principal completo, para revisarlo.
    res, _, _ = ajustar(d, "pct_18_34")
    # Resumen de statsmodels.
    print(res.summary())


# Solo se ejecuta main() cuando se lanza el fichero como programa.
if __name__ == "__main__":
    # Punto de entrada.
    main()
