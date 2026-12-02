# Lista doblemente enlazada
# Cada nodo guarda un dato y dos referencias:
# sig -> nodo siguiente
# ant -> nodo anterior

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.sig = None
        self.ant = None


class ListaDoble:
    def __init__(self):
        self.cabeza = None
        self.cola = None

    def agregar(self, dato):
        """Agrega un elemento al final de la lista."""
        nuevo = Nodo(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
            return

        nuevo.ant = self.cola
        self.cola.sig = nuevo
        self.cola = nuevo

    def mostrar_adelante(self):
        """Recorre la lista desde la cabeza hasta la cola."""
        actual = self.cabeza
        elementos = []

        while actual is not None:
            elementos.append(str(actual.dato))
            actual = actual.sig

        print(" <-> ".join(elementos) if elementos else "Lista vacía")

    def mostrar_atras(self):
        """Recorre la lista desde la cola hasta la cabeza."""
        actual = self.cola
        elementos = []

        while actual is not None:
            elementos.append(str(actual.dato))
            actual = actual.ant

        print(" <-> ".join(elementos) if elementos else "Lista vacía")


if __name__ == "__main__":
    lista = ListaDoble()

    lista.agregar(10)
    lista.agregar(20)
    lista.agregar(30)

    print("Recorrido de izquierda a derecha:")
    lista.mostrar_adelante()

    print("Recorrido de derecha a izquierda:")
    lista.mostrar_atras()
