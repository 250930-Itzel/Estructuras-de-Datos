# Transcripción de las imágenes: Lista doblemente enlazada

Este documento reúne el texto y los códigos que aparecen en las imágenes compartidas.

## 1. Definición

**Lista doblemente enlazada**

Una lista doblemente enlazada es una estructura de datos lineal compuesta por nodos donde cada elemento almacena su valor y mantiene dos referencias o punteros: uno hacia el nodo siguiente y otro hacia el nodo anterior.

## 2. Estructura y características

A diferencia de la lista simple (que solo puede recorrerse de izquierda a derecha), la lista doblemente enlazada permite la navegación bidireccional.

- **Nodo típico:** Contiene tres atributos: dato, siguiente (apunta al nodo posterior) y anterior (apunta al nodo previo).
- **Cabeza (cabeza / head):** Referencia al primer nodo de la lista. Su puntero anterior siempre es None (o NULL).
- **Cola (cola / tail):** Referencia al último nodo de la lista. Su puntero siguiente siempre es None (o NULL).

## 3. Código de la imagen: listenlaz.py

La siguiente transcripción conserva los nombres de clases, atributos y métodos que se alcanzan a leer en las capturas.

El código completo está en el archivo `lista_doble_imagen.py`.

## 4. Código de la imagen: ESTACIONES.PY

Las capturas también muestran una simulación de una línea de metro mediante una lista doblemente enlazada. El archivo `estaciones.py` contiene la transcripción completa del código visible en las imágenes de estaciones, incluyendo los métodos `agregar_estacion`, `avanzar` y `retroceder`.

## 5. Nota sobre la transcripción

Se transcribió el contenido legible de las capturas. Se conservaron los términos y nombres visibles; los nombres de archivos se organizaron dentro de esta carpeta para que sea sencillo identificar cada ejemplo.
