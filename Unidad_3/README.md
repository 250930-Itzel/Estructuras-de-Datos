# Unidad 3 – Listas doblemente enlazadas

## Actividad: ejemplo de lista doblemente enlazada

Una lista doblemente enlazada es una estructura de datos lineal formada por nodos. Cada nodo almacena un dato y dos referencias: `sig` apunta al siguiente nodo y `ant` apunta al nodo anterior. Esto permite recorrer la estructura en ambos sentidos.

## Archivos de la actividad

| Archivo | Contenido |
|---|---|
| `lista_doble.py` | Ejemplo básico con inserción y recorrido hacia adelante y hacia atrás. |
| `listenlaz.py` | Ejemplo sencillo de creación de nodos y enlaces dobles. |
| `estaciones.py` | Aplicación práctica que simula el desplazamiento de un tren entre estaciones. |
| `diagrama_lista_doble.svg` | Diagrama visual de los nodos y sus referencias. |
| `evidencia_ejecucion.txt` | Salida obtenida al ejecutar el programa de estaciones. |
| `guia_exposicion.md` | Explicación breve para presentar el ejercicio. |

## Estructura de un nodo

- **Dato:** valor o información que almacena.
- **`sig`:** referencia al nodo siguiente.
- **`ant`:** referencia al nodo anterior.

En una lista no vacía, el primer nodo tiene `ant = None` y el último nodo tiene `sig = None`.

## Diagrama

Abre el archivo `diagrama_lista_doble.svg` desde GitHub o descárgalo para visualizar las conexiones bidireccionales.

## Cómo ejecutar los ejemplos

Abre una terminal en la carpeta `Unidad_3` y ejecuta cualquiera de estos comandos:

```bash
python lista_doble.py
python listenlaz.py
python estaciones.py
```

## Resultado comprobado de estaciones.py

El archivo `evidencia_ejecucion.txt` contiene la salida de la ejecución de prueba del ejemplo `estaciones.py`. El tren inicia en Estación Central, avanza a Universidad y Aeropuerto, detecta que llegó al final y retrocede a Universidad.

## Conclusión

La lista doblemente enlazada permite avanzar y retroceder entre elementos porque cada nodo mantiene referencias al siguiente y al anterior. La simulación del metro demuestra su utilidad para representar recorridos con movimiento en ambas direcciones.
