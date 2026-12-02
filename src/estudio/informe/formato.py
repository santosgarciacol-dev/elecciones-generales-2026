"""Formato de cifras y tablas según docs/guia_estilo.md.

- Coma decimal y punto de millar: 24.487.414; 33,1.
- Porcentajes y puntos con un decimal; índices con dos; proporciones y
  coeficientes con tres.
- Intervalos con los mismos decimales que la estimación: 0,214 [0,187; 0,241].
"""


def numero(x, decimales=1):
    """Número con coma decimal y punto de millar.

    Python escribe 1234567.891 como "1,234,567.89" con el formato
    "{:,.2f}"; se intercambian después la coma y el punto.
    """
    texto = f"{x:,.{decimales}f}"
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def porcentaje(proporcion, decimales=1):
    """Una proporción de 0 a 1 como porcentaje: 0.0829 -> "8,3 %"."""
    return f"{numero(proporcion * 100, decimales)} %"


def puntos(proporcion, decimales=1, signo=True):
    """Diferencia de proporciones en puntos porcentuales: 0.024 -> "+2,4"."""
    valor = proporcion * 100
    texto = numero(valor, decimales)
    if signo and valor > 0:
        texto = "+" + texto
    return texto


def intervalo(inferior, superior, decimales=1, en_puntos=True):
    """Intervalo entre corchetes: [0,8; 4,0]."""
    f = (lambda v: numero(v * 100, decimales)) if en_puntos else (lambda v: numero(v, decimales))
    return f"[{f(inferior)}; {f(superior)}]"


def tabla_markdown(cabecera, filas):
    """Tabla en Markdown a partir de una lista de cabeceras y una lista de
    filas (listas de textos ya formateados)."""
    lineas = ["| " + " | ".join(cabecera) + " |",
              "|" + "|".join(["---"] * len(cabecera)) + "|"]
    for fila in filas:
        lineas.append("| " + " | ".join(str(c) for c in fila) + " |")
    return "\n".join(lineas)
