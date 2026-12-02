"""Ejecuta el contraste de H10 y sus sensibilidades.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.modelos.ejecutar_h10

Escribe datos/procesados/h10/resultados.csv (una fila por especificación).
Origen de los datos: Centro de Investigaciones Sociológicas, estudio 3584.
"""

from pathlib import Path

import pandas as pd

from estudio.leer.cis import leer_3584
from estudio.modelos.h10 import BLOQUES_CON_REGIONALES, BLOQUES_PRINCIPAL, contrastar

RAIZ = Path(__file__).resolve().parents[3]
ZIP_3584 = RAIZ / "datos" / "originales" / "cis" / "3584" / "MD3584.zip"
SALIDA = RAIZ / "datos" / "procesados" / "h10"

# Primera fila: la medida principal del pre-registro. Las demás, las
# comprobaciones de sensibilidad que el pre-registro enumera.
ESPECIFICACIONES = [
    {"nombre": "principal", "bloques": BLOQUES_PRINCIPAL, "corte": 7, "edad_mayor": 45},
    {"nombre": "corte 6", "bloques": BLOQUES_PRINCIPAL, "corte": 6, "edad_mayor": 45},
    {"nombre": "corte 8", "bloques": BLOQUES_PRINCIPAL, "corte": 8, "edad_mayor": 45},
    {"nombre": "con regionales", "bloques": BLOQUES_CON_REGIONALES, "corte": 7, "edad_mayor": 45},
    {"nombre": "18-29 frente a 30 o más", "bloques": BLOQUES_PRINCIPAL, "corte": 7, "edad_mayor": 30},
]


def main():
    datos = leer_3584(ZIP_3584)
    filas = []
    for e in ESPECIFICACIONES:
        r = contrastar(datos, e["bloques"], e["corte"], e["edad_mayor"])
        filas.append({"especificacion": e["nombre"], **r})
    tabla = pd.DataFrame(filas)
    SALIDA.mkdir(parents=True, exist_ok=True)
    tabla.to_csv(SALIDA / "resultados.csv", index=False)
    print(tabla.to_string())


if __name__ == "__main__":
    main()
