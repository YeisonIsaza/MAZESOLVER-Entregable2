import time
import heapq
from collections import deque
import copy
import os
from algoritmos.utilidades import imprimir_laberinto


def distancia_manhattan(x1: int, y1: int, x2: int, y2: int) -> int:
    """Implementacion de la heuristica"""
    return abs(x1 - x2) + abs(y1 - y2)

    #Filtra los nodos vecinos para saber cuales son paredes y cuales son posibles caminos
def obtener_vecinos(laberinto: list, x: int, y: int) -> list:
    """Retorna las coordenadas adyacentes que no son paredes."""
    filas, columnas = len(laberinto), len(laberinto[0])
    vecinos = []
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < filas and 0 <= ny < columnas:
            if laberinto[nx][ny] in (0, 2, 3):
                vecinos.append((nx, ny))
    return vecinos

    #Construye la ruta dependiendo del metodo seleccionado
def reconstruir_ruta(padres: dict, fin: tuple, laberinto: list) -> list:
    """Genera la lista de pasos final y marca la matriz con el estado 3 (Ruta)."""
    ruta = []
    actual = fin
    while actual in padres and padres[actual] is not None:
        ruta.append(actual)
        laberinto[actual[0]][actual[1]] = 3
        actual = padres[actual]
    if actual is not None:
        ruta.append(actual)
        laberinto[actual[0]][actual[1]] = 3
    ruta.reverse()
    return ruta

    #Metodo para ejecutar el modo en vivo de paso por paso
def ejecutar_modo_tortuga(laberinto):
    """Limpia la consola y muestra el estado actual para hacer una demo visual"""
    os.system('cls' if os.name == 'nt' else 'clear')
    imprimir_laberinto(laberinto)
    time.sleep(0.03)  # Ajusta este valor si quieres que la animacion sea mas rapida o lenta

    #Metodo para resolver en metodo A* Heuristica
def resolver_a_star(laberinto_original: list, inicio: tuple, fin: tuple, modo_visual: bool = False) -> tuple:
    """Algoritmo A* con trazabilidad y Modo Visual opcional."""
    laberinto = copy.deepcopy(laberinto_original)
    inicio_tiempo = time.perf_counter()

    if not os.path.exists("exportaciones"): os.makedirs("exportaciones")
    log_traza = open("exportaciones/traza_ejecucion.txt", "w", encoding='utf-8')
    log_traza.write(f"Iniciando resolucion A* desde {inicio} hasta {fin}\n")

    cola_prioridad = []
    heapq.heappush(cola_prioridad, (0, inicio))

    costos_g = {inicio: 0}
    padres = {inicio: None}
    nodos_explorados = 0

    while cola_prioridad:
        prioridad_actual, actual = heapq.heappop(cola_prioridad)
        nodos_explorados += 1

        log_traza.write(f"Paso {nodos_explorados}: Visitando nodo {actual} (f={prioridad_actual})\n")

        if actual == fin:
            log_traza.write("¡Meta alcanzada!\n")
            break

        for vecino in obtener_vecinos(laberinto, actual[0], actual[1]):
            nuevo_costo_g = costos_g[actual] + 1

            if vecino not in costos_g or nuevo_costo_g < costos_g[vecino]:
                costos_g[vecino] = nuevo_costo_g
                h = distancia_manhattan(vecino[0], vecino[1], fin[0], fin[1])
                f_costo = nuevo_costo_g + h
                heapq.heappush(cola_prioridad, (f_costo, vecino))
                padres[vecino] = actual
                if vecino != fin and vecino != inicio:
                    laberinto[vecino[0]][vecino[1]] = 2

                    # [NUEVO] Disparador visual para demostracion en vivo
        if modo_visual: ejecutar_modo_tortuga(laberinto)

    log_traza.close()
    ruta = reconstruir_ruta(padres, fin, laberinto) if fin in padres else []
    tiempo = time.perf_counter() - inicio_tiempo
    return laberinto, ruta, nodos_explorados, tiempo

    #Metodo para resolver el laberinto utilizando BFS
def resolver_bfs(laberinto_original: list, inicio: tuple, fin: tuple, modo_visual: bool = False) -> tuple:
    laberinto = copy.deepcopy(laberinto_original)
    inicio_tiempo = time.perf_counter()
    cola = deque([inicio])
    padres = {inicio: None}
    nodos_explorados = 0
    while cola:
        actual = cola.popleft()
        nodos_explorados += 1
        if actual == fin: break
        for vecino in obtener_vecinos(laberinto, actual[0], actual[1]):
            if vecino not in padres:
                cola.append(vecino)
                padres[vecino] = actual
                if vecino != fin and vecino != inicio:
                    laberinto[vecino[0]][vecino[1]] = 2
        if modo_visual: ejecutar_modo_tortuga(laberinto)
    ruta = reconstruir_ruta(padres, fin, laberinto) if fin in padres else []
    return laberinto, ruta, nodos_explorados, time.perf_counter() - inicio_tiempo

    # Metodo para resolver el laberinto utilizando DFS
def resolver_dfs(laberinto_original: list, inicio: tuple, fin: tuple, modo_visual: bool = False) -> tuple:
    laberinto = copy.deepcopy(laberinto_original)
    inicio_tiempo = time.perf_counter()
    pila = [inicio]
    padres = {inicio: None}
    nodos_explorados = 0
    while pila:
        actual = pila.pop()
        nodos_explorados += 1
        if actual == fin: break
        for vecino in obtener_vecinos(laberinto, actual[0], actual[1]):
            if vecino not in padres:
                pila.append(vecino)
                padres[vecino] = actual
                if vecino != fin and vecino != inicio:
                    laberinto[vecino[0]][vecino[1]] = 2
        if modo_visual: ejecutar_modo_tortuga(laberinto)
    ruta = reconstruir_ruta(padres, fin, laberinto) if fin in padres else []
    return laberinto, ruta, nodos_explorados, time.perf_counter() - inicio_tiempo