"""Monta el borrador del informe: une los capítulos de informe/capitulos/,
sustituye cada marca «<!-- incluir: fichero.md -->» por la pieza
generada de informe/generado/ y numera las tablas en orden («Tabla @»
pasa a «Tabla 1», «Tabla 2»...).

Ejecutar desde la raíz del proyecto, después de estudio.informe.generar:
    uv run python -m estudio.informe.montar
Escribe informe/borrador.md.
"""

import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[3]
CAPITULOS = RAIZ / "informe" / "capitulos"
GENERADO = RAIZ / "informe" / "generado"
SALIDA = RAIZ / "informe" / "borrador.md"


def montar(capitulos=CAPITULOS, generado=GENERADO):
    """Devuelve el texto del informe completo con las tablas numeradas."""
    partes = []
    # sorted(): los capítulos en orden por su número (00_, 01_...).
    for capitulo in sorted(Path(capitulos).glob("*.md")):
        texto = capitulo.read_text(encoding="utf-8")
        # Cada marca de inclusión se cambia por el contenido de la pieza.
        texto = re.sub(
            r"<!-- incluir: (.+?) -->",
            lambda m: (Path(generado) / m.group(1)).read_text(encoding="utf-8"),
            texto,
        )
        partes.append(texto)
    documento = "\n\n".join(partes)

    # Numeración de tablas y de gráficos, cada una por separado.
    for etiqueta in ["Tabla", "Gráfico"]:
        documento = _numerar(documento, etiqueta)
    return documento


def _numerar(documento, etiqueta):
    """Numera las marcas «etiqueta @». Los títulos llevan «**etiqueta @**»;
    las referencias del texto, «(etiqueta @)». Los títulos se numeran en
    orden; cada referencia toma el número del siguiente título que
    aparece tras ella (el texto cita la tabla o el gráfico antes de
    mostrarlo)."""
    marca = f"{etiqueta} @"
    titulos = [m.start() for m in re.finditer(re.escape(f"**{marca}**"), documento)]

    def numero_de(posicion):
        for i, inicio in enumerate(titulos, start=1):
            if inicio >= posicion:
                return i
        return len(titulos)

    trozos, ultimo = [], 0
    for m in re.finditer(re.escape(marca), documento):
        trozos.append(documento[ultimo:m.start()])
        if documento[max(0, m.start() - 2):m.start()] == "**":
            n = titulos.index(m.start() - 2) + 1
        else:
            n = numero_de(m.start())
        trozos.append(f"{etiqueta} {n}")
        ultimo = m.end()
    trozos.append(documento[ultimo:])
    return "".join(trozos)


def main():
    SALIDA.write_text(montar(), encoding="utf-8")
    print("escrito", SALIDA)


if __name__ == "__main__":
    main()
