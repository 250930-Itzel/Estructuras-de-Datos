# Ejemplo: lista doblemente enlazada

## Objetivo
Implementar en Python una lista doblemente enlazada y demostrar que se puede recorrer en ambos sentidos.

## ¿Qué es?
Es una estructura de datos lineal formada por nodos. Cada nodo almacena un dato y dos referencias: una al nodo siguiente (`sig`) y otra al nodo anterior (`ant`).

## Estructura de un nodo
- `dato`: valor que almacena el nodo.
- `sig`: referencia al nodo siguiente.
- `ant`: referencia al nodo anterior.

La lista mantiene una `cabeza` (primer nodo) y una `cola` (último nodo). En el primer nodo, `ant` vale `None`; en el último, `sig` vale `None`.

## Funcionamiento del ejemplo
1. Se crea una lista vacía.
2. Se agregan los valores 10, 20 y 30 al final.
3. Cada inserción actualiza los enlaces en ambas direcciones.
4. `mostrar_adelante()` recorre desde la cabeza hasta la cola.
5. `mostrar_atras()` recorre desde la cola hasta la cabeza.

## Código
El archivo `lista_doble.py` contiene las clases `Nodo` y `ListaDoble`, el método para agregar elementos y los dos recorridos.

## Ejecución
Desde la terminal, dentro de esta carpeta, ejecuta:

```bash
python lista_doble.py
```

### Salida esperada

```text
Recorrido de izquierda a derecha:
10 <-> 20 <-> 30
Recorrido de derecha a izquierda:
30 <-> 20 <-> 10
```

## Conclusión
La lista doblemente enlazada permite avanzar y retroceder entre sus nodos gracias a las referencias `sig` y `ant`. Por eso ofrece navegación bidireccional, a diferencia de una lista simplemente enlazada.
