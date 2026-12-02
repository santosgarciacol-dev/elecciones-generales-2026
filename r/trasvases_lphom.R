# Inferencia ecológica con lphom (Romero, Pavía, Martín y Romero, 2020;
# Pavía, 2023). Versión del paquete fijada en el pre-registro: 0.3.5-7.
#
# Uso: Rscript r/trasvases_lphom.R <origen.csv> <destino.csv> <salida_prefijo>
#   origen.csv y destino.csv: una fila por unidad territorial (las mismas
#   y en el mismo orden) y una columna por categoría; la primera columna
#   es el código de la unidad.
#   Escribe <salida_prefijo>_proporciones.csv (VTM.complete, filas =
#   origen, columnas = destino, en tanto por uno), <salida_prefijo>_votos.csv
#   (VTM.complete.votes) y <salida_prefijo>_resumen.csv (HETe y versiones).

argumentos <- commandArgs(trailingOnly = TRUE)
stopifnot(length(argumentos) == 3)

suppressPackageStartupMessages(library(lphom))
stopifnot(as.character(packageVersion("lphom")) == "0.3.5.7")

origen <- read.csv(argumentos[1], row.names = 1, check.names = FALSE)
destino <- read.csv(argumentos[2], row.names = 1, check.names = FALSE)
# Las unidades tienen que ser las mismas y en el mismo orden.
stopifnot(identical(rownames(origen), rownames(destino)))

# Opción del pre-registro: new_and_exit_voters = "raw".
resultado <- lphom(origen, destino, new_and_exit_voters = "raw", verbose = FALSE)

prefijo <- argumentos[3]
write.csv(resultado$VTM.complete, paste0(prefijo, "_proporciones.csv"))
write.csv(resultado$VTM.complete.votes, paste0(prefijo, "_votos.csv"))
write.csv(
  data.frame(
    HETe = resultado$HETe,
    unidades = nrow(origen),
    lphom = as.character(packageVersion("lphom")),
    lpSolve = as.character(packageVersion("lpSolve")),
    R = R.version.string
  ),
  paste0(prefijo, "_resumen.csv"),
  row.names = FALSE
)
