"""H10. Disponibilidad electoral de los jóvenes (pre-registro, H10).

Entre los votantes que consideran más de un partido, ¿los de 18 a 29
años consideran partidos de bloques distintos en mayor proporción que
los de 45 o más?

Reglas: docs/preregistro.md (H10) y docs/decisiones.md (02/12/2026,
«H10: detalles de cálculo»).
"""

import math

import numpy as np
import pandas as pd

# Semilla fija del bootstrap (regla 2.5 del pre-registro).
SEMILLA = 20261129
REPLICAS = 1000

# Código de P6 «no conoce». Los demás códigos que no son nota (96 no
# procede, 98 no sabe, 99 no contesta) no hacen falta por nombre: basta
# con comprobar si el valor está entre 0 y 10.
NO_CONOCE = 97

# Seis partidos de la medida principal, por su número en P6, y su bloque.
BLOQUES_PRINCIPAL = {
    1: "derecha",    # PP
    2: "izquierda",  # PSOE
    3: "derecha",    # Vox
    4: "izquierda",  # Frente Amplio
    5: "izquierda",  # Podemos
    6: "derecha",    # Se Acabó La Fiesta
}

# Sensibilidad: además, los partidos regionales con los grupos de H7.
BLOQUES_CON_REGIONALES = {
    **BLOQUES_PRINCIPAL,   # "**" copia aquí todas las parejas del otro diccionario
    7: "izquierda",   # Adelante Andalucía
    8: "izquierda",   # CHA
    9: "ninguno",     # Teruel Existe
    10: "izquierda",  # MÉS (PSM-Entesa)
    11: "izquierda",  # Més per Menorca
    12: "ninguno",    # CCa
    13: "ninguno",    # Nueva Canarias
    14: "ninguno",    # PRC
    15: "ninguno",    # UPL
    16: "ninguno",    # Soria Ya!
    17: "ninguno",    # Por Ávila
    18: "izquierda",  # ERC
    19: "ninguno",    # Junts
    20: "izquierda",  # CUP
    21: "izquierda",  # Compromís
    22: "izquierda",  # BNG
    23: "izquierda",  # EH Bildu
    24: "derecha",    # UPN
    25: "ninguno",    # Geroa Bai
    26: "ninguno",    # EAJ-PNV
}


def clasificar(df, bloques=BLOQUES_PRINCIPAL, corte=7):
    """Añade a cada entrevista si entra en el análisis, si está
    disponible y si cruza de bloque.

    df: tabla de leer_3584.
    bloques: diccionario {número de partido en P6: bloque}.
    corte: nota mínima para «considerar» un partido (7 en la medida
        principal; 6 y 8 en la sensibilidad).

    Devuelve una copia de df con tres columnas nuevas (True/False):
    - valido: tiene al menos una nota de 0 a 10 o un «no conoce» en los
      seis partidos principales (decisión, punto 3);
    - disponible: considera dos partidos o más;
    - cruza: considera al menos uno de izquierda y uno de derecha.
    """
    salida = df.copy()

    # Para cada partido, ¿lo considera? Nota entre el corte y 10.
    # .between(a, b) da True si el valor está entre a y b (incluidos).
    # «No conoce», «no sabe», «no contesta» y «no procede» (97, 98, 99,
    # 96) no están entre el corte y 10, así que dan False.
    considera = pd.DataFrame({
        k: salida[f"PROBPARTIDOS_{k}"].between(corte, 10) for k in bloques
    })

    # Válido: alguna nota de 0 a 10 o «no conoce» en los seis principales.
    principales = [f"PROBPARTIDOS_{k}" for k in BLOQUES_PRINCIPAL]
    respuesta_valida = salida[principales].apply(
        lambda col: col.between(0, 10) | (col == NO_CONOCE)
    )
    # .any(axis=1): True si alguna columna de la fila es True.
    salida["valido"] = respuesta_valida.any(axis=1)

    # Disponible: número de partidos considerados (True cuenta como 1).
    salida["disponible"] = considera.sum(axis=1) >= 2

    # Cruza: considera algún partido de izquierda y alguno de derecha.
    izquierda = [k for k, b in bloques.items() if b == "izquierda"]
    derecha = [k for k, b in bloques.items() if b == "derecha"]
    salida["cruza"] = considera[izquierda].any(axis=1) & considera[derecha].any(axis=1)
    return salida


def proporcion_cruza(df, grupo):
    """Proporción ponderada de los que cruzan entre los disponibles válidos
    de un grupo. grupo: Serie de True/False alineada con df."""
    d = df[grupo & df["valido"] & df["disponible"]]
    return (d["peso"] * d["cruza"]).sum() / d["peso"].sum()


def nivel_disponibles(df, grupo):
    """Proporción ponderada de disponibles entre los válidos de un grupo."""
    v = df[grupo & df["valido"]]
    return (v["peso"] * v["disponible"]).sum() / v["peso"].sum()


def joven(t):
    """18 a 29 años."""
    return t["edad"].between(18, 29)


def mayor_de(edad):
    """Devuelve una función que marca a los de esa edad o más."""
    def mayor(t):
        return t["edad"] >= edad
    return mayor


def diferencia(df, grupo_a, grupo_b):
    """Proporción que cruza en el grupo a menos la del grupo b."""
    return proporcion_cruza(df, grupo_a(df)) - proporcion_cruza(df, grupo_b(df))


def bootstrap(df, grupo_a, grupo_b, replicas=REPLICAS, semilla=SEMILLA):
    """Diferencias de las réplicas bootstrap (regla 2.5 del pre-registro).

    En cada réplica se remuestrean con reemplazo las entrevistas dentro
    de cada provincia (cada provincia conserva su número de entrevistas)
    y se recalcula la diferencia ponderada.
    """
    # Generador de números aleatorios con semilla fija: da siempre la
    # misma secuencia, así que el resultado se puede reproducir.
    generador = np.random.default_rng(semilla)
    # Posiciones (0, 1, 2...) de las filas de cada provincia.
    provincias = df["provincia"].to_numpy()
    posiciones = [np.flatnonzero(provincias == p) for p in sorted(set(provincias))]
    diferencias = np.empty(replicas)
    for i in range(replicas):
        # En cada provincia, tantas filas como tiene, elegidas al azar con
        # reemplazo (una misma entrevista puede salir varias veces).
        elegidas = np.concatenate([
            generador.choice(pos, size=len(pos), replace=True) for pos in posiciones
        ])
        muestra = df.iloc[elegidas]
        diferencias[i] = diferencia(muestra, grupo_a, grupo_b)
    return diferencias


def wald(df, grupo_a, grupo_b):
    """Ampliación (no decide el veredicto): intervalo de Wald al 95 % de
    una diferencia de proporciones (tema 5 de Fundamentos de
    Estadística), con el tamaño efectivo de Kish de cada grupo para
    tener en cuenta los pesos: n_ef = (suma de w)² / suma de w²."""
    partes = []
    for grupo in (grupo_a(df), grupo_b(df)):
        d = df[grupo & df["valido"] & df["disponible"]]
        p = (d["peso"] * d["cruza"]).sum() / d["peso"].sum()
        n_ef = d["peso"].sum() ** 2 / (d["peso"] ** 2).sum()
        partes.append((p, n_ef))
    (p1, n1), (p2, n2) = partes
    error = math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    return (p1 - p2) - 1.96 * error, (p1 - p2) + 1.96 * error


def veredicto(estimacion, inferior, superior, umbral=0.05):
    """Regla de H10 (y regla común 3 del pre-registro):

    - apoyada: estimación de al menos 5 puntos y el intervalo entero por
      encima de 0;
    - refutada: límite superior del intervalo por debajo de 5 puntos;
    - no concluyente: cualquier otro caso.
    """
    if estimacion >= umbral and inferior > 0:
        return "apoyada"
    if superior < umbral:
        return "refutada"
    return "no concluyente"


def contrastar(df, bloques=BLOQUES_PRINCIPAL, corte=7, edad_mayor=45):
    """Contraste completo para una especificación. Devuelve un diccionario
    con los niveles de disponibilidad, las proporciones que cruzan, la
    diferencia, los intervalos, los tamaños y el veredicto."""
    c = clasificar(df, bloques, corte)
    mayor = mayor_de(edad_mayor)

    estimacion = diferencia(c, joven, mayor)
    reps = bootstrap(c, joven, mayor)
    inferior, superior = np.percentile(reps, [2.5, 97.5])
    w_inf, w_sup = wald(c, joven, mayor)

    return {
        "corte": corte,
        "edad_mayor": edad_mayor,
        "partidos": "con regionales" if bloques is BLOQUES_CON_REGIONALES else "seis",
        "disponibles_jovenes": nivel_disponibles(c, joven(c)),
        "disponibles_mayores": nivel_disponibles(c, mayor(c)),
        "cruza_jovenes": proporcion_cruza(c, joven(c)),
        "cruza_mayores": proporcion_cruza(c, mayor(c)),
        "diferencia": estimacion,
        "ic_bootstrap_inf": inferior,
        "ic_bootstrap_sup": superior,
        "ic_wald_inf": w_inf,
        "ic_wald_sup": w_sup,
        "n_disponibles_jovenes": int((joven(c) & c["valido"] & c["disponible"]).sum()),
        "n_disponibles_mayores": int((mayor(c) & c["valido"] & c["disponible"]).sum()),
        "veredicto": veredicto(estimacion, inferior, superior),
    }
