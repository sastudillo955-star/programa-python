# ---------------------------------------------------------
# Problema 4 - Videoteca Digital
# ---------------------------------------------------------

videoteca = [
    ["Avengers Endgame", 2019, 9, "Acción"],
    ["Frozen", 2013, 8, "Animación"],
    ["Dune", 2021, 9, "Ciencia Ficción"],
    ["The Batman", 2022, 8, "Acción"],
    ["Encanto", 2021, 8, "Animación"],
    ["Interstellar", 2014, 10, "Drama"],
    ["Top Gun Maverick", 2022, 9, "Acción"]
]

def contar_titulos(matriz, calificacion_minima, anio_limite):

    contador = 0

    for titulo in matriz:

        nombre = titulo[0]
        anio = titulo[1]
        calificacion = titulo[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


calificacion_requerida = 8
anio_requerido = 2020

resultado = contar_titulos(
    videoteca,
    calificacion_requerida,
    anio_requerido
)

print("======================================")
print("      REPORTE VIDEOTECA DIGITAL")
print("======================================")

print("Calificación mínima requerida:", calificacion_requerida)
print("Año mínimo requerido:", anio_requerido)

print("--------------------------------------")

print("Cantidad de títulos que cumplen")
print("los criterios establecidos:", resultado)

print("======================================")