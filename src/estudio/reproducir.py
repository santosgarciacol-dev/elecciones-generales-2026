"""Reproduce todos los resultados del estudio, en orden.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.reproducir

Necesita los datos originales en datos/originales/ (ver docs/fuentes.md
para descargarlos) y R con lphom para la inferencia ecológica (ver
README.md, «Requisitos»). La inferencia ecológica tarda entre media hora
y una hora y usa mucha memoria en Madrid y Barcelona.
"""

from estudio.graficos import figuras
from estudio.indices import linea_base
from estudio.informe import generar, montar
from estudio.modelos import ejecutar_h10
from estudio.trasvases import validacion_2019_2023

PASOS = [
    ("Índices de la línea de base 2019-2023", linea_base.main),
    ("H10 (CIS 3584)", ejecutar_h10.main),
    ("Inferencia ecológica 2019-2023 y comparación con el CIS 3420", validacion_2019_2023.main),
    ("Gráficos", figuras.main),
    ("Secciones generadas del informe", generar.main),
    ("Borrador del informe", montar.main),
]


def main():
    for i, (nombre, paso) in enumerate(PASOS, start=1):
        print(f"\n[{i}/{len(PASOS)}] {nombre}")
        paso()


if __name__ == "__main__":
    main()
