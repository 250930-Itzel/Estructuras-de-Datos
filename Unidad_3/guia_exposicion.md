# Guía breve para explicar la lista doblemente enlazada

## ¿Qué es?
Es una estructura de datos formada por nodos conectados entre sí. Cada nodo tiene un dato y dos referencias: una al siguiente nodo y otra al anterior.

## ¿Qué significan las variables del programa?
- `nombre`: guarda el nombre de la estación.
- `sig`: apunta a la estación siguiente.
- `ant`: apunta a la estación anterior.
- `cabeza`: identifica la primera estación de la línea.
- `actual`: indica en qué estación se encuentra el tren.

## ¿Cómo funciona el ejemplo del metro?
1. Se crea una línea de metro vacía.
2. Se agregan Estación Central, Estación Universidad y Estación Aeropuerto.
3. Al agregar una estación, se conecta el enlace hacia adelante con `sig` y el enlace hacia atrás con `ant`.
4. El método `avanzar()` cambia la posición del tren a la estación siguiente.
5. El método `retroceder()` cambia la posición a la estación anterior.
6. Si el tren está en el final o en el inicio, el programa muestra un mensaje y no intenta avanzar fuera de la lista.

## ¿Por qué es doblemente enlazada?
Porque desde cada estación se puede conocer tanto la estación siguiente como la anterior. Por eso el recorrido es bidireccional.

## Ejemplo de respuesta si la maestra pregunta
**¿Cuál es la diferencia con una lista simplemente enlazada?**  
La lista simplemente enlazada solo guarda la referencia al siguiente nodo. La doblemente enlazada también guarda la referencia al anterior, por lo que permite recorrerla en ambos sentidos.
