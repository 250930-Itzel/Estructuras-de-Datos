"""Estructuras de datos implementadas con nodos propios."""
from nodos import NodoSimple, NodoDoble

class MatrizPuertas:
    def __init__(self, filas=2, columnas=5):
        self.filas, self.columnas = filas, columnas
        self.datos = [[None for _ in range(columnas)] for _ in range(filas)]
    def asignar(self, vuelo, fila, columna):
        if not (0 <= fila < self.filas and 0 <= columna < self.columnas):
            raise IndexError("Puerta fuera de los límites.")
        if self.datos[fila][columna] is not None:
            raise ValueError("La puerta ya está ocupada.")
        self.datos[fila][columna] = vuelo
    def liberar_por_codigo(self, codigo):
        for i in range(self.filas):
            for j in range(self.columnas):
                v = self.datos[i][j]
                if v is not None and v.codigo == codigo:
                    self.datos[i][j] = None
                    return True
        return False
    def mostrar(self):
        print("\n--- MATRIZ DE PUERTAS ---")
        for i in range(self.filas):
            for j in range(self.columnas):
                v = self.datos[i][j]
                print(f"[F{i+1}-P{j+1}: {v.codigo if v else 'LIBRE':^10}]", end=" ")
            print()

class ListaSimple:
    def __init__(self):
        self.cabeza, self.tamano = None, 0
    def insertar_inicio(self, dato):
        n = NodoSimple(dato); n.siguiente = self.cabeza; self.cabeza = n; self.tamano += 1
    def insertar_final(self, dato):
        n = NodoSimple(dato)
        if self.cabeza is None: self.cabeza = n
        else:
            a = self.cabeza
            while a.siguiente: a = a.siguiente
            a.siguiente = n
        self.tamano += 1
    def buscar(self, clave, atributo="codigo"):
        a = self.cabeza
        while a:
            if getattr(a.dato, atributo, None) == clave: return a.dato
            a = a.siguiente
        return None
    def recorrer(self):
        a = self.cabeza
        if a is None: print("Bitácora vacía.")
        while a: print(a.dato); a = a.siguiente
    def esta_vacia(self): return self.cabeza is None

class ListaDoble:
    def __init__(self):
        self.cabeza, self.cola, self.tamano = None, None, 0
    def insertar_final(self, dato):
        n = NodoDoble(dato)
        if self.cabeza is None: self.cabeza = self.cola = n
        else:
            n.anterior = self.cola; self.cola.siguiente = n; self.cola = n
        self.tamano += 1
    def buscar(self, codigo):
        a = self.cabeza
        while a:
            if a.dato.codigo == codigo: return a.dato
            a = a.siguiente
        return None
    def eliminar(self, codigo):
        a = self.cabeza
        while a:
            if a.dato.codigo == codigo:
                if a.anterior: a.anterior.siguiente = a.siguiente
                else: self.cabeza = a.siguiente
                if a.siguiente: a.siguiente.anterior = a.anterior
                else: self.cola = a.anterior
                self.tamano -= 1
                return a.dato
            a = a.siguiente
        return None
    def recorrer_adelante(self):
        a = self.cabeza
        if a is None: print("No hay vuelos activos.")
        while a: print(a.dato); a = a.siguiente
    def recorrer_atras(self):
        a = self.cola
        if a is None: print("No hay vuelos activos.")
        while a: print(a.dato); a = a.anterior
    def esta_vacia(self): return self.cabeza is None

class ListaCircular:
    def __init__(self): self.ultimo, self.actual, self.tamano = None, None, 0
    def insertar(self, dato):
        n = NodoSimple(dato)
        if self.ultimo is None: self.ultimo = n; n.siguiente = n; self.actual = n
        else: n.siguiente = self.ultimo.siguiente; self.ultimo.siguiente = n; self.ultimo = n
        self.tamano += 1
    def siguiente_turno(self):
        if self.actual is None: return None
        dato = self.actual.dato; self.actual = self.actual.siguiente; return dato
    def recorrer(self):
        if self.ultimo is None: print("No hay tripulantes."); return
        primero = self.ultimo.siguiente; a = primero
        while True:
            print(a.dato); a = a.siguiente
            if a is primero: break

class Cola:
    def __init__(self): self.frente, self.final, self.tamano = None, None, 0
    def enqueue(self, dato):
        n = NodoSimple(dato)
        if self.final is None: self.frente = self.final = n
        else: self.final.siguiente = n; self.final = n
        self.tamano += 1
    def dequeue(self):
        if self.frente is None: return None
        dato = self.frente.dato; self.frente = self.frente.siguiente
        if self.frente is None: self.final = None
        self.tamano -= 1; return dato
    def peek(self): return None if self.frente is None else self.frente.dato
    def is_empty(self): return self.frente is None
    def recorrer(self):
        a = self.frente
        if a is None: print("Fila de abordaje vacía.")
        while a: print(a.dato); a = a.siguiente

class Pila:
    def __init__(self): self.tope, self.tamano = None, 0
    def push(self, dato):
        n = NodoSimple(dato); n.siguiente = self.tope; self.tope = n; self.tamano += 1
    def pop(self):
        if self.tope is None: return None
        dato = self.tope.dato; self.tope = self.tope.siguiente; self.tamano -= 1; return dato
    def peek(self): return None if self.tope is None else self.tope.dato
    def is_empty(self): return self.tope is None
    def recorrer(self):
        a = self.tope
        if a is None: print("Bodega vacía.")
        while a: print(a.dato); a = a.siguiente
