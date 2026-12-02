# Ejemplo: lista doblemente enlazada – Línea de metro

## Objetivo
Representar una línea de metro mediante una lista doblemente enlazada en Python.

## ¿Cómo funciona?
Cada objeto `Estacion` almacena el nombre de una estación y dos referencias:
- `sig`: apunta a la estación siguiente.
- `ant`: apunta a la estación anterior.

La clase `LineaMetro` administra la lista y mantiene:
- `cabeza`: primera estación.
- `actual`: estación donde se encuentra el tren.

## Operaciones
1. `agregar_estacion(nombre)`: agrega una estación al final y conecta los nodos en ambas direcciones.
2. `avanzar()`: mueve el tren a la estación siguiente, si existe.
3. `retroceder()`: mueve el tren a la estación anterior, si existe.

## Ejemplo utilizado
- Estación Central
- Estación Universidad
- Estación Aeropuerto

El programa avanza desde la primera estación hasta la última e intenta avanzar una vez más para mostrar el mensaje de llegada. Después retrocede a la estación Universidad.

## Ejecución
Desde la terminal, dentro de esta carpeta, ejecuta:

```bash
python estaciones.py
```

## Conclusión
Este ejemplo muestra una aplicación práctica de la lista doblemente enlazada: el tren puede desplazarse hacia adelante y hacia atrás porque cada estación conoce tanto a la siguiente como a la anterior.
