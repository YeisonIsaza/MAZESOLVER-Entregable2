import random


def generar_laberinto_dfs(filas: int, columnas: int, semilla: int = None) -> list:
    """
    Genera un laberinto utilizando DFS (Recursive Backtracking) iterativo.
    [NUEVO] Se añade la opcion de 'semilla' para reproducibilidad de experimentos.
    """
    # Si el usuario provee una semilla, inicializamos el motor aleatorio con ella
    if semilla is not None:
        random.seed(semilla)

    # Asegurar dimensiones impares para el correcto posicionamiento de paredes
    filas = filas if filas % 2 != 0 else filas + 1
    columnas = columnas if columnas % 2 != 0 else columnas + 1

    # Inicializar matriz con paredes (1)
    laberinto = [[1 for _ in range(columnas)] for _ in range(filas)]

    inicio_x, inicio_y = 1, 1
    laberinto[inicio_x][inicio_y] = 0
    pila = [(inicio_x, inicio_y)]

    # Direcciones con saltos de 2 celdas
    direcciones = [(-2, 0), (2, 0), (0, -2), (0, 2)]

    while pila:
        x, y = pila[-1]
        vecinos_validos = []

        for dx, dy in direcciones:
            nx, ny = x + dx, y + dy
            if 0 < nx < filas - 1 and 0 < ny < columnas - 1 and laberinto[nx][ny] == 1:
                vecinos_validos.append((nx, ny, dx, dy))

        if vecinos_validos:
            nx, ny, dx, dy = random.choice(vecinos_validos)
            # Conexion de nodos: se elimina la pared intermedia (pasillo)
            laberinto[x + (dx // 2)][y + (dy // 2)] = 0
            laberinto[nx][ny] = 0
            pila.append((nx, ny))
        else:
            pila.pop()

    # Restaurar semilla a la normalidad por si otros procesos usan random
    if semilla is not None:
        random.seed()

    # Definicion de nodos de entrada y salida
    laberinto[1][0] = 0
    laberinto[filas - 2][columnas - 1] = 0

    return laberinto


def validar_conectividad(laberinto: list) -> bool:
    """
    Verifica mediante un recorrido BFS si todas las celdas de camino (0) son alcanzables.
    Esto demuestra tecnicamente que el grafo generado es conexo y no tiene islas.
    """
    filas, columnas = len(laberinto), len(laberinto[0])
    inicio = (1, 1)
    visitados = set()
    pila = [inicio]

    # Contar cuantas celdas de camino existen en la matriz
    caminos_totales = sum(fila.count(0) for fila in laberinto)

    while pila:
        actual = pila.pop()
        if actual not in visitados:
            visitados.add(actual)
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = actual[0] + dx, actual[1] + dy
                if 0 <= nx < filas and 0 <= ny < columnas and laberinto[nx][ny] == 0:
                    pila.append((nx, ny))

    # Si los visitados igualan a los caminos totales, el laberinto es valido
    return len(visitados) == caminos_totales