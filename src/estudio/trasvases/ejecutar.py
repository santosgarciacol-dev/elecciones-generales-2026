"""Ejecuta lphom (en R) con las tablas de votos por unidad.

Python prepara las dos tablas (origen y destino), las escribe en
datos/intermedios/, llama al script r/trasvases_lphom.R con Rscript y
lee las matrices que devuelve.
"""

import subprocess
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parents[3]
SCRIPT_R = RAIZ / "r" / "trasvases_lphom.R"
# Ruta de Rscript instalada con winget (docs/decisiones.md, 02/12/2026).
RSCRIPT = Path(r"C:\Program Files\R\R-4.6.2\bin\Rscript.exe")


def ejecutar_lphom(tabla_origen, tabla_destino, carpeta, nombre):
    """Estima la matriz de transferencias entre dos elecciones.

    tabla_origen, tabla_destino: tablas unidad x categoría de
        votos_por_unidad (mismas unidades).
    carpeta: dónde se escriben las entradas y las salidas.
    nombre: prefijo de los ficheros ("2019_2023", por ejemplo).

    Devuelve un diccionario con las matrices "proporciones" y "votos"
    (filas = categorías de origen, columnas = de destino) y "resumen".
    """
    # Las dos tablas con las mismas unidades y en el mismo orden.
    if not tabla_origen.index.equals(tabla_destino.index):
        raise ValueError("Las unidades de origen y destino no coinciden")

    carpeta = Path(carpeta)
    carpeta.mkdir(parents=True, exist_ok=True)
    origen_csv = carpeta / f"{nombre}_origen.csv"
    destino_csv = carpeta / f"{nombre}_destino.csv"
    tabla_origen.to_csv(origen_csv)
    tabla_destino.to_csv(destino_csv)

    prefijo = carpeta / nombre
    # cwd=RAIZ para que R lea el .Renviron del proyecto (librería de R).
    # check=True: si R falla, Python lanza un error en lugar de seguir.
    subprocess.run(
        [str(RSCRIPT), str(SCRIPT_R), str(origen_csv), str(destino_csv), str(prefijo)],
        cwd=RAIZ, check=True, capture_output=True, text=True,
    )

    return {
        "proporciones": pd.read_csv(f"{prefijo}_proporciones.csv", index_col=0),
        "votos": pd.read_csv(f"{prefijo}_votos.csv", index_col=0),
        "resumen": pd.read_csv(f"{prefijo}_resumen.csv"),
    }


def es_error_de_memoria(mensaje):
    """True si el mensaje de error de R es de falta de memoria.

    R escribe, por ejemplo, «Error: cannot allocate vector of size
    753.0 Gb». Con R en castellano el texto puede salir traducido
    («no se puede ubicar un vector de tamaño...»).
    """
    texto = (mensaje or "").lower()
    claves = ["cannot allocate", "no se puede ubicar", "memory", "memoria"]
    # any(...) es True si al menos una de las claves aparece en el texto.
    return any(clave in texto for clave in claves)


def _ultima_linea(mensaje):
    """Última línea no vacía de un mensaje de error, para guardarla."""
    lineas = [linea.strip() for linea in (mensaje or "").splitlines() if linea.strip()]
    return lineas[-1] if lineas else ""


def _agrupar_por_distrito(tabla):
    """Agrupa las unidades de una provincia por distrito censal.

    Los códigos de unidad empiezan por su tipo ("S", "D" o "M") seguido
    de la sección, el distrito o el municipio. Las secciones y los
    restos de distrito pasan a su distrito (caracteres 1 a 7: provincia,
    municipio y distrito); los municipios se quedan como están.
    """
    clave = tabla.index.to_series().map(
        lambda u: u if u.startswith("M") else "D" + u[1:8]
    )
    return tabla.groupby(clave.values).sum()


def ejecutar_por_provincia(tabla_origen, tabla_destino, carpeta, nombre):
    """Estima una matriz por provincia y las suma (decisión del 02/12/2026,
    punto 9).

    Devuelve un diccionario con "votos" (matriz de España, suma de las
    provincias), "proporciones" (sus filas normalizadas) y "provincias"
    (una fila por provincia con unidades, HETe y si se agrupó por
    distrito por falta de memoria).
    """
    # La provincia son los caracteres 1 y 2 del código de unidad.
    provincia = tabla_origen.index.str[1:3]
    total = None
    filas = []
    for prov in sorted(set(provincia)):
        origen = tabla_origen[provincia == prov]
        destino = tabla_destino.loc[origen.index]
        agrupada = False
        motivo = ""
        try:
            r = ejecutar_lphom(origen, destino, carpeta, f"{nombre}_{prov}")
        except subprocess.CalledProcessError as error:
            # Solo se agrupa por distrito si R se ha quedado sin memoria.
            # Cualquier otro error se vuelve a lanzar ("raise"), para que
            # se vea y no se cambie la unidad de análisis sin motivo.
            if not es_error_de_memoria(error.stderr):
                raise
            motivo = _ultima_linea(error.stderr)
            origen = _agrupar_por_distrito(origen)
            destino = _agrupar_por_distrito(destino)
            r = ejecutar_lphom(origen, destino, carpeta, f"{nombre}_{prov}")
            agrupada = True
        # Suma de matrices de votos. .add con fill_value=0 suma aunque una
        # provincia no tenga alguna fila o columna (por ejemplo, sin
        # nuevos electores netos).
        total = r["votos"] if total is None else total.add(r["votos"], fill_value=0)
        filas.append({
            "provincia": prov,
            "unidades": len(origen),
            "HETe": float(r["resumen"]["HETe"].iloc[0]),
            "agrupada_por_distrito": agrupada,
            "motivo_agrupacion": motivo,
        })
    total = total.fillna(0)
    return {
        "votos": total,
        "proporciones": total.div(total.sum(axis=1), axis=0),
        "provincias": pd.DataFrame(filas),
    }
