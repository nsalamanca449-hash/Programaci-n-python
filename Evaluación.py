
# Matriz de películas: [Título, Año, Calificación, Género]

videoteca = [
    ["Avatar", 2009, 8.5, "Ciencia ficción"],
    ["Interestelar", 2014, 9.0, "Ciencia ficción"],
    ["Intensamente 2", 2024, 9.2, "Animación"],
    ["Oppenheimer", 2023, 9.0, "Drama"],
    ["Titanic", 1997, 8.0, "Romance"],
    ["Dune 2", 2024, 8.8, "Ciencia ficción"],
    ["Barbie", 2023, 7.5, "Comedia"],
    ["El origen", 2010, 8.8, "Acción"]
]

# Criterios de selección
umbral_calificacion = 8.5
anio_limite = 2020

# Función para contar títulos que cumplen ambos criterios
def contar_titulos(matriz, umbral, anio):
    contador = 0

    for pelicula in matriz:
        if pelicula[2] >= umbral and pelicula[1] >= anio:
            contador += 1

    return contador

# Llamada a la función
total = contar_titulos(
    videoteca,
    umbral_calificacion,
    anio_limite
)

# Mostrar resultado
print("Total de títulos que cumplen los criterios:", total)
