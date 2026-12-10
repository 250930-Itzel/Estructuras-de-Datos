"""Merge Sort y Bubble Sort propios; no usan sort() ni sorted()."""
def _merge(izq, der, clave):
    if izq is None: return der
    if der is None: return izq
    if clave(izq.dato) <= clave(der.dato):
        r = izq; r.siguiente = _merge(izq.siguiente, der, clave)
    else:
        r = der; r.siguiente = _merge(izq, der.siguiente, clave)
    return r

def _dividir(cabeza):
    if cabeza is None or cabeza.siguiente is None: return cabeza, None
    lento, rapido = cabeza, cabeza.siguiente
    while rapido and rapido.siguiente:
        lento = lento.siguiente; rapido = rapido.siguiente.siguiente
    mitad = lento.siguiente; lento.siguiente = None
    return cabeza, mitad

def merge_sort_lista_simple(lista, clave=lambda v: v.codigo):
    def ordenar(n):
        if n is None or n.siguiente is None: return n
        i, d = _dividir(n)
        return _merge(ordenar(i), ordenar(d), clave)
    lista.cabeza = ordenar(lista.cabeza)
    return lista

def bubble_sort_lista_doble(lista, clave=lambda v: v.prioridad):
    cambio = True
    while cambio:
        cambio = False; a = lista.cabeza
        while a and a.siguiente:
            b = a.siguiente
            if clave(a.dato) < clave(b.dato):
                a.dato, b.dato = b.dato, a.dato; cambio = True
            a = b
    return lista
