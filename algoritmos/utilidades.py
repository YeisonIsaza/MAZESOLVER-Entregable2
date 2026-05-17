import os


def imprimir_laberinto(laberinto: list):
    """
    Renderiza la matriz en consola.
    0: Camino libre, 1: Pared (█), 2: Nodo explorado (.), 3: Ruta final (*)
    """
    for fila in laberinto:
        linea = ""
        for celda in fila:
            if celda == 1:
                linea += "██"
            elif celda == 2:
                linea += " ."
            elif celda == 3:
                linea += " *"
            else:
                linea += "  "
        print(linea)


    #Metodo para exportar el laberinto a un txt
def exportar_laberinto_txt(laberinto: list, nombre_archivo: str):
    """Exporta el laberinto actual a un archivo de texto."""
    if not nombre_archivo.endswith(".txt"):
        nombre_archivo += ".txt"

    #ruta a la que se va a exportar
    directorio = os.path.join(os.getcwd(), "exportaciones")
    if not os.path.exists(directorio):
        os.makedirs(directorio)

    ruta_salida = os.path.join(directorio, nombre_archivo)

    with open(ruta_salida, 'w', encoding='utf-8') as archivo:
        for fila in laberinto:
            linea = ""
            for celda in fila:
                if celda == 1:
                    linea += "#"
                elif celda == 2:
                    linea += "."
                elif celda == 3:
                    linea += "*"
                else:
                    linea += " "
            archivo.write(linea + "\n")
    #imprimir el mensaje de exito si la exportacion salio bien
    print(f"Exportacion exitosa: {ruta_salida}")


    #metodo para analizar la complejidad teniendo en cuenta la cantidad de nodos explorables relacionados con la ruta real
def analizar_complejidad_grafo(laberinto: list) -> float:
    """
    Calcula el factor de ramificacion promedio del laberinto.
    Ayuda a entender tecnicamente que tan complejo es el grafo generado
    """
    nodos_camino = 0
    conexiones_totales = 0

    for r in range(1, len(laberinto) - 1):
        for c in range(1, len(laberinto[0]) - 1):
            if laberinto[r][c] in (0, 2, 3):  # Si es un nodo de camino transitable
                nodos_camino += 1
                vecinos = 0
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    if laberinto[r + dr][c + dc] in (0, 2, 3):
                        vecinos += 1
                conexiones_totales += vecinos

    # Retorna el promedio de conexiones por nodo
    return conexiones_totales / nodos_camino if nodos_camino > 0 else 0