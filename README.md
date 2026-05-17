MazeSolver Pro es una aplicación de consola desarrollada en Python orientada al diseño, análisis y resolución de laberintos perfectos mediante Teoría de Grafos. El sistema implementa algoritmos de generación procedimental y permite evaluar de forma comparativa la eficiencia de tres algoritmos de búsqueda y optimización: BFS, DFS y A*.

Este proyecto fue desarrollado para el área académica de Desarrollo del Pensamiento Analítico 3.


## Características Principales

* **Generación Estructural Perfecta:** Creación de laberintos mediante DFS Iterativo (Recursive Backtracking), lo que garantiza un Árbol de Expansión Mínima (MST) con solución única y sin caminos redundantes o ciclos.
* **Validación de Conectividad:** Módulo de verificación basado en BFS que asegura matemáticamente que el grafo generado sea conexo y libre de celdas inaccesibles o islas.
* **Duelo de Algoritmos:** Implementación y comparación de tres estrategias de búsqueda:
    * **BFS (Búsqueda en Anchura):** Garantiza ruta óptima.
    * **DFS (Búsqueda en Profundidad):** Búsqueda rápida de soluciones alternas.
    * **A* :** Optimización heurística mediante la Distancia de Manhattan.
* **Trazabilidad de Procesos:** Registro paso a paso del orden de expansión de los nodos en archivos de texto log.
* **Análisis Gráfico y Estadístico (Benchmark):** Automatización de pruebas de rendimiento en múltiples dimensiones (desde 10x10 hasta 100x100) con exportación de métricas a archivos CSV y autogeneración de gráficas comparativas analíticas en formato PNG.
* **Modo Tortuga:** Animación y renderizado en tiempo real dentro de la consola para visualizar el flujo físico de exploración de los algoritmos.
* **Sistema de Semillas:** Capacidad de replicar y reconstruir laberintos específicos para auditorías de código y experimentos en igualdad de condiciones.



## Arquitectura del Proyecto

El software se diseñó bajo los principios de responsabilidad única y modularidad:


MazeSolver-Pro/
│
├── main.py                     # Centro de control y menús interactivos del usuario
├── .gitignore                  # Exclusiones de archivos temporales para Git
├── README.md                   # Documentación general del proyecto
│
├── algoritmos/                 # Paquete principal de lógica interna
│   
│   ├── generador.py            # Algoritmo DFS de construcción y validación de conectividad
│   ├── solucionadores.py       # Motores de búsqueda (BFS, DFS, A*) y Modo Tortuga
│   └── utilidades.py           # Funciones de renderizado, exportación TXT y cálculo de ramificación
│
└── exportaciones/              # Directorio automatizado de salida
    ├── benchmark_resultados.csv # Datos estadísticos delimitados por ';' para Excel
    ├── traza_ejecucion.txt     # Historial analítico de la última ruta evaluada por A*
    ├── grafica_tiempos.png     # Gráfica de barras comparativa de tiempos de ejecución
    └── grafica_nodos.png       # Gráfica de barras comparativa de eficiencia en nodos


Tecnologías y Dependencias
El sistema está construido sobre Python 3 y se divide en dos entornos tecnológicos:

Componentes Nativos
heapq: Gestión de colas de prioridad con estructura de datos Heap para el algoritmo A*.

collections (deque): Estructuras de colas dobles optimizadas para el flujo FIFO de BFS.

copy: Clonación profunda de matrices para garantizar la integridad del mapa base.

time: Monitoreo y cronometraje de alta precisión para el análisis de rendimiento.

csv, os, sys: Persistencia de datos, manipulación del sistema de archivos y control del entorno de ejecución.

Dependencias Externas (Instaladas vía PIP)
Matplotlib: Motor gráfico para procesar datos estadísticos y plasmar las comparativas de rendimiento en diagramas de barras.

Numpy: Tratamiento de vectores numéricos y organización de ejes para la correcta representation visual en las gráficas.

