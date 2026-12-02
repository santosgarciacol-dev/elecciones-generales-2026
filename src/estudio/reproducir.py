"""Reproduce todos los resultados del estudio, en orden.

Ejecutar desde la raíz del proyecto:
    uv run python -m estudio.reproducir

Necesita los datos originales en datos/originales/ (ver docs/fuentes.md
para descargarlos) y R con lphom para la inferencia ecológica (ver
README.md, «Requisitos»). La inferencia ecológica tarda entre media hora
y una hora y usa mucha memoria en Madrid y Barcelona.
"""

from estudio.graficos import figuras
from estudio.exploratorio import geografia_voto, participacion_municipal, provisional_definitivo_2023
from estudio.indices import (
    bloques, institucionalizacion, linea_base, provisional_2026, serie_historica, serie_participacion,
)
from estudio.informe import generar, montar
from estudio.modelos import ejecutar_h10, h1_cis, h2_municipal, h7b, h9
from estudio.trasvases import municipal_2023_2026, validacion_2019_2023

PASOS = [
    ("Índices de la línea de base 2019-2023", linea_base.main),
    ("H10 (CIS 3584)", ejecutar_h10.main),
    ("Índices de 2026 con los provisionales", provisional_2026.main),
    ("Serie de participación 1977-2026", serie_participacion.main),
    ("Serie de volatilidad 1977-2026", serie_historica.main),
    ("H9 (provisional)", h9.main),
    ("H7b (provisional)", h7b.main),
    ("H1, fuente 3584", h1_cis.main),
    ("Exploratorio: participación por municipio", participacion_municipal.main),
    ("Exploratorio: volatilidad entre bloques", bloques.main),
    ("Exploratorio: institucionalización e innovación", institucionalizacion.main),
    ("Exploratorio: provisional frente a definitivo (2023)", provisional_definitivo_2023.main),
    ("Exploratorio: transferencias 2023-2026 por municipio", municipal_2023_2026.main),
    ("Exploratorio: geografía del voto", geografia_voto.main),
    ("H2, sensibilidad municipal", h2_municipal.main),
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
