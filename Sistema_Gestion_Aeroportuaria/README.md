# Aeropuerto Inteligente — Sistema de Gestión Aeroportuaria

Proyecto final de Estructuras de Datos en Python, desarrollado como aplicación interactiva de consola.

## Funciones
- Administración de vuelos activos y finalizados.
- Asignación de puertas mediante matriz fija 2 × 5.
- Fila de pasajeros para abordaje.
- Rotación de tripulación.
- Administración de equipaje.
- Consultas y reportes ordenados.

## Estructuras solicitadas
| Estructura | Uso |
|---|---|
| Matriz bidimensional | Puertas de embarque |
| Lista simple | Bitácora de vuelos finalizados |
| Lista doble | Vuelos activos; recorrido adelante/atrás |
| Lista circular | Turnos de tripulación |
| Cola FIFO | Pasajeros en espera de abordar |
| Pila LIFO | Equipaje en bodega |
| Merge Sort | Ordenar vuelos finalizados por código |
| Bubble Sort | Ordenar vuelos activos por prioridad |

## Archivos
- `modelos.py`: clases Vuelo, Pasajero, Tripulante y Equipaje.
- `nodos.py`: NodoSimple y NodoDoble.
- `estructuras.py`: implementación de las seis estructuras.
- `ordenamiento.py`: algoritmos propios de ordenamiento.
- `main.py`: menú principal e integración.

## Ejecución
Requiere Python 3.8 o superior. No necesita dependencias externas.

```bash
python main.py
```

El programa precarga 10 vuelos, 10 pasajeros, 4 tripulantes y 4 equipajes.

## Restricciones
No se utilizan `append()`, `pop()`, `sort()`, `sorted()`, `collections.deque` ni `queue.Queue` para implementar las estructuras. La matriz fija utiliza listas de Python, tal como permite la consigna.

## Integrantes
- Integrante 1: ______________________________
- Integrante 2: ______________________________
- Grupo: _____________________________________

## Declaración de uso de IA
Se utilizó una herramienta de inteligencia artificial como apoyo para elaborar y revisar una propuesta inicial de código y documentación. Los integrantes deben revisar, comprender, probar y poder explicar el funcionamiento de todos los archivos.

Los datos y operaciones son ficticios y tienen fines exclusivamente académicos.
