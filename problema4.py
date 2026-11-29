# Problema 4 - Videoteca digital
# Datos ficticios para comprobar el algoritmo.
def contar_titulos(catalogo, umbral, anio_limite):
    contador = 0
    for titulo, anio, calificacion, genero in catalogo:
        if calificacion >= umbral and anio >= anio_limite:
            contador += 1
    return contador


def main():
    catalogo = [
        ['Horizonte', 2022, 9, 'Aventura'],
        ['El viaje', 2020, 8, 'Drama'],
        ['Luz nocturna', 2019, 9, 'Suspenso'],
        ['La isla', 2024, 7, 'Aventura'],
        ['Nuevo mundo', 2025, 8.5, 'Ciencia ficción'],
        ['Memorias', 2018, 7, 'Drama'],
        ['El bosque', 2021, 8, 'Fantasía']
    ]
    umbral = 8
    anio_limite = 2020
    total = contar_titulos(catalogo, umbral, anio_limite)
    print('VIDEOTECA DIGITAL')
    print(f'Calificación mínima: {umbral}')
    print(f'Año mínimo: {anio_limite}')
    print(f'Total de títulos que cumplen ambos criterios: {total}')


if __name__ == '__main__':
    main()
