import sys
import os
import csv
import matplotlib.pyplot as plt
import numpy as np
from algoritmos.generador import generar_laberinto_dfs, validar_conectividad
from algoritmos.solucionadores import resolver_bfs, resolver_dfs, resolver_a_star
from algoritmos.utilidades import imprimir_laberinto, exportar_laberinto_txt, analizar_complejidad_grafo


def guardar_benchmark_csv(resultados_lista):
    """Exporta los datos de rendimiento a CSV"""
    ruta = "exportaciones/benchmark_resultados.csv"
    cabecera = ["Tamano", "Algoritmo", "Tiempo_s", "Nodos_Explorados", "Longitud_Ruta"]

    if not os.path.exists("exportaciones"):
        os.makedirs("exportaciones")

    archivo_nuevo = not os.path.exists(ruta)

    with open(ruta, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter=';')
        if archivo_nuevo: writer.writerow(cabecera)
        writer.writerows(resultados_lista)

    print(f"\nDatos exportados correctamente en: {ruta}")


def generar_graficas_benchmark(resultados, dimensiones):
    """Genera graficas de barras comparativas utilizando matplotlib"""
    tiempos, nodos = {'BFS': [], 'DFS': [], 'A*': []}, {'BFS': [], 'DFS': [], 'A*': []}

    for dim in dimensiones:
        tam_str = f"{dim}x{dim}"
        for res in resultados:
            if res[0] == tam_str:
                alg = res[1]
                tiempos[alg].append(float(res[2]))
                nodos[alg].append(int(res[3]))

    x = np.arange(len(dimensiones))
    width = 0.25

    # Grafica Tiempos
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    ax1.bar(x - width, tiempos['BFS'], width, label='BFS', color='#4C72B0')
    ax1.bar(x, tiempos['DFS'], width, label='DFS', color='#55A868')
    ax1.bar(x + width, tiempos['A*'], width, label='A*', color='#C44E52')
    ax1.set_ylabel('Tiempo (segundos)')
    ax1.set_title('Comparacion de Tiempos de Ejecucion por Algoritmo')
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"{d}x{d}" for d in dimensiones])
    ax1.legend()
    ax1.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig("exportaciones/grafica_tiempos.png")
    plt.close(fig1)

    # Grafica Nodos
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    ax2.bar(x - width, nodos['BFS'], width, label='BFS', color='#4C72B0')
    ax2.bar(x, nodos['DFS'], width, label='DFS', color='#55A868')
    ax2.bar(x + width, nodos['A*'], width, label='A*', color='#C44E52')
    ax2.set_ylabel('Cantidad de Nodos Explorados')
    ax2.set_title('Eficiencia de Busqueda (Menos nodos = Mejor)')
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"{d}x{d}" for d in dimensiones])
    ax2.legend()
    ax2.grid(axis='y', linestyle='--', alpha=0.7)
    plt.savefig("exportaciones/grafica_nodos.png")
    plt.close(fig2)

    print("Graficas generadas: 'grafica_tiempos.png' y 'grafica_nodos.png'.")

    #metodo para crear el benchmark completo
def ejecutar_benchmark_completo():
    dimensiones = [10, 30, 50, 80, 100]
    datos_csv = []

    print("\n" + "-" * 55)
    print(" INICIANDO BENCHMARK GRAFICO Y ANALITICO ")
    print("-" * 55)

    for dim in dimensiones:
        lab = generar_laberinto_dfs(dim, dim)
        inicio, fin = (1, 0), (len(lab) - 2, len(lab[0]) - 1)

        res = [
            ("BFS", resolver_bfs(lab, inicio, fin)),
            ("DFS", resolver_dfs(lab, inicio, fin)),
            ("A*", resolver_a_star(lab, inicio, fin))
        ]

        for nombre, (lab_r, ruta, nodos, t) in res:
            datos_csv.append([f"{dim}x{dim}", nombre, f"{t:.6f}", nodos, len(ruta)])

        print(f"Pruebas para matriz de {dim}x{dim} procesadas.")

    guardar_benchmark_csv(datos_csv)
    generar_graficas_benchmark(datos_csv, dimensiones)

    #Metodo principal, donde se llama al resto de metodos y se muestra el menu de opciones
def main():
    laberinto_actual = None

    #Despliega el menu de opciones
    while True:
        print("\n" + "-" * 45)
        print("               MAZESOLVER PRO")
        print("-" * 45)
        print("1. Generar y Validar Laberinto")
        print("2. Resolver Laberinto Generado")
        print("3. Ejecutar Benchmarks (Generar CSV y Graficas)")
        print("4. Exportar Laberinto Actual a TXT")
        print("5. Salir")
        print("-" * 45)

        op = input("\nSeleccione una accion: ")


        #Se hacen los casos depende de la opcion seleccionada
        if op == '1':
            try:
                f = int(input("Filas: "))
                c = int(input("Columnas: "))

                #Preguntar por Semilla

                sem_str = input(
                    "Ingrese una semilla numerica para reproducibilidad (O presione Enter para aleatorio): ")
                semilla = int(sem_str) if sem_str.strip() else None

                laberinto_actual = generar_laberinto_dfs(f, c, semilla)
                print("\nLaberinto Generado:")
                imprimir_laberinto(laberinto_actual)

                es_conexo = validar_conectividad(laberinto_actual)
                print(f"\nEstado de conectividad: {'OPERACIONAL (MST Valido)' if es_conexo else 'ERROR (Islas)'}")

                #Mostrar factor de ramificacion
                complejidad = analizar_complejidad_grafo(laberinto_actual)
                print(f"Factor de Ramificacion Promedio: {complejidad:.2f} rutas/nodo")


            except ValueError:
                print("Debe ingresar datos validos")

        elif op == '2':
            if not laberinto_actual:
                print("Primero debe generar un laberinto")
                continue

            print("\nSeleccione el algoritmo de resolucion:")
            print("1. BFS (Búsqueda en Anchura)")
            print("2. DFS (Búsqueda en Profundidad)")
            print("3. A* (Heurística Manhattan + Trazabilidad)")
            alg = input("Seleccion: ")

            #Preguntar por Modo Tortuga
            animar = input("¿Activar Modo Tortuga para ver busqueda en tiempo real? (s/n): ").strip().lower() == 's'
            if animar and len(laberinto_actual) > 40:
                print("El modo visual en matrices grandes toma bastante tiempo")

            inicio, fin = (1, 0), (len(laberinto_actual) - 2, len(laberinto_actual[0]) - 1)

            if alg == '1':
                lab_res, ruta, nodos, t = resolver_bfs(laberinto_actual, inicio, fin, modo_visual=animar)
                if animar: imprimir_laberinto(lab_res)  # Reimprimir estado final
                print(f"\n[BFS] Resuelto en {t:.5f}s | Nodos explorados: {nodos} | Longitud ruta: {len(ruta)}")
            elif alg == '2':
                lab_res, ruta, nodos, t = resolver_dfs(laberinto_actual, inicio, fin, modo_visual=animar)
                if animar: imprimir_laberinto(lab_res)
                print(f"\n[DFS] Resuelto en {t:.5f}s | Nodos explorados: {nodos} | Longitud ruta: {len(ruta)}")
            elif alg == '3':
                lab_res, ruta, nodos, t = resolver_a_star(laberinto_actual, inicio, fin, modo_visual=animar)
                if animar: imprimir_laberinto(lab_res)
                print(f"\n[A*] Resuelto en {t:.5f}s | Nodos explorados: {nodos} | Longitud ruta: {len(ruta)}")
                print("Revise 'exportaciones/traza_ejecucion.txt' para ver historial de exploracion")
            else:
                print("Opcion invalida.")

        elif op == '3':
            ejecutar_benchmark_completo()

        elif op == '4':
            if not laberinto_actual:
                print("No hay un laberinto activo.")
                continue
            nombre = input("Ingrese nombre de archivo: ")
            exportar_laberinto_txt(laberinto_actual, nombre)

        elif op == '5':
            print("Cerrando MazeSolver Pro...")
            sys.exit(0)

        else:
            print("Opcion no reconocida.")


if __name__ == "__main__":
    main()