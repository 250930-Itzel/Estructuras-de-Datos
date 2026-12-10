"""Sistema de Gestión Aeroportuaria. Ejecutar: python main.py"""
from modelos import Vuelo, Pasajero, Tripulante, Equipaje
from estructuras import MatrizPuertas, ListaSimple, ListaDoble, ListaCircular, Cola, Pila
from ordenamiento import merge_sort_lista_simple, bubble_sort_lista_doble

class SistemaAeropuerto:
    def __init__(self):
        self.puertas = MatrizPuertas(2, 5)
        self.vuelos_activos, self.vuelos_finalizados = ListaDoble(), ListaSimple()
        self.tripulacion, self.fila_abordaje, self.bodega = ListaCircular(), Cola(), Pila()
        self.cargar_datos()

    def cargar_datos(self):
        datos = (
            ("AER101","Ciudad de México","Monterrey","08:30",2),
            ("AER102","Puebla","Cancún","09:15",1),
            ("AER103","Guadalajara","Tijuana","10:00",3),
            ("AER104","Ciudad de México","Madrid","11:40",1),
            ("AER105","Mérida","Veracruz","12:20",2),
            ("AER106","Querétaro","Monterrey","13:10",3),
            ("AER107","Oaxaca","Ciudad de México","14:00",2),
            ("AER108","Cancún","Houston","15:30",1),
            ("AER109","León","Tijuana","16:20",3),
            ("AER110","Ciudad de México","Bogotá","17:45",1))
        for k, d in enumerate(datos):
            f, c = divmod(k, 5); puerta = f"F{f+1}-P{c+1}"
            v = Vuelo(d[0], d[1], d[2], d[3], d[4], puerta)
            self.vuelos_activos.insertar_final(v); self.puertas.asignar(v, f, c)
        pasajeros = (
            ("P001","Ana López","AER101","12A"),("P002","Carlos Ruiz","AER102","08B"),
            ("P003","María Torres","AER103","14C"),("P004","Luis Gómez","AER104","03A"),
            ("P005","Sofía Díaz","AER105","10D"),("P006","Pedro Cruz","AER106","16A"),
            ("P007","Elena Mora","AER107","07C"),("P008","Diego Flores","AER108","02B"),
            ("P009","Laura Reyes","AER109","11A"),("P010","Jorge Silva","AER110","05D"))
        for p in pasajeros: self.fila_abordaje.enqueue(Pasajero(*p))
        for t in (("T01","Gabriela Méndez","Piloto"),("T02","Roberto Castillo","Copiloto"),
                  ("T03","Fernanda Ríos","Sobrecargo"),("T04","Miguel Herrera","Sobrecargo")):
            self.tripulacion.insertar(Tripulante(*t))
        for e in (("EQ001","Ana López","AER101","Maleta mediana"),
                  ("EQ002","Carlos Ruiz","AER102","Maleta grande"),
                  ("EQ003","María Torres","AER103","Equipaje de mano"),
                  ("EQ004","Luis Gómez","AER104","Maleta pequeña")):
            self.bodega.push(Equipaje(*e))

    def registrar_vuelo(self):
        codigo = input("Código: ").strip().upper()
        if not codigo or self.vuelos_activos.buscar(codigo) or self.vuelos_finalizados.buscar(codigo):
            print("Código vacío o ya registrado."); return
        origen, destino = input("Origen: ").strip(), input("Destino: ").strip()
        hora = input("Hora (HH:MM): ").strip()
        try:
            prioridad = int(input("Prioridad (1 alta, 2 media, 3 baja): "))
            if prioridad not in (1,2,3): raise ValueError("Prioridad inválida.")
            fila = int(input("Fila de puerta (1-2): ")) - 1
            col = int(input("Columna de puerta (1-5): ")) - 1
            v = Vuelo(codigo, origen, destino, hora, prioridad, f"F{fila+1}-P{col+1}")
            self.puertas.asignar(v, fila, col); self.vuelos_activos.insertar_final(v)
            print("Vuelo registrado y puerta asignada.")
        except (ValueError, IndexError) as e: print("No se pudo registrar:", e)

    def registrar_pasajero(self):
        ident = input("ID pasajero: ").strip().upper()
        nombre = input("Nombre: ").strip()
        vuelo = input("Código de vuelo: ").strip().upper()
        asiento = input("Asiento: ").strip().upper()
        if not ident or not nombre or not asiento: print("Todos los campos son obligatorios."); return
        if self.vuelos_activos.buscar(vuelo) is None: print("Vuelo activo inexistente."); return
        self.fila_abordaje.enqueue(Pasajero(ident, nombre, vuelo, asiento))
        print("Pasajero agregado a la cola.")

    def abordar(self):
        p = self.fila_abordaje.dequeue()
        if p is None: print("No hay pasajeros esperando."); return
        v = self.vuelos_activos.buscar(p.vuelo)
        if v is None: print("El vuelo ya no está activo; pasajero retirado de la cola."); return
        p.estado = "ABORDADO"; v.pasajeros_abordados += 1
        print("Abordaje realizado:", p)

    def equipaje(self):
        print("1 Registrar | 2 Retirar último | 3 Consultar tope | 4 Mostrar")
        op = input("Opción: ").strip()
        if op == "1":
            e = Equipaje(input("Etiqueta: ").strip().upper(), input("Pasajero: ").strip(),
                         input("Vuelo: ").strip().upper(), input("Descripción: ").strip())
            self.bodega.push(e); print("Equipaje agregado.")
        elif op == "2": print("Retirado:", self.bodega.pop() or "Pila vacía.")
        elif op == "3": print("Tope:", self.bodega.peek() or "Pila vacía.")
        elif op == "4": self.bodega.recorrer()
        else: print("Opción no válida.")

    def finalizar_vuelo(self):
        cod = input("Código del vuelo finalizado: ").strip().upper()
        v = self.vuelos_activos.eliminar(cod)
        if v is None: print("No se encontró el vuelo."); return
        v.estado = "FINALIZADO"; self.puertas.liberar_por_codigo(cod)
        self.vuelos_finalizados.insertar_final(v)
        print("Vuelo archivado y puerta liberada.")

    def reportes(self):
        print("1 Vuelos activos por prioridad (Burbuja)")
        print("2 Vuelos finalizados por código (Merge Sort)")
        op = input("Opción: ").strip()
        if op == "1":
            bubble_sort_lista_doble(self.vuelos_activos); self.vuelos_activos.recorrer_adelante()
        elif op == "2":
            merge_sort_lista_simple(self.vuelos_finalizados); self.vuelos_finalizados.recorrer()
        else: print("Opción no válida.")

    def menu(self):
        while True:
            print("\n" + "="*54 + "\n       AEROPUERTO INTELIGENTE\n  SISTEMA DE GESTIÓN AEROPORTUARIA\n" + "="*54)
            print("1 Mostrar puertas | 2 Registrar vuelo | 3 Vuelos activos adelante")
            print("4 Vuelos activos atrás | 5 Consultar vuelo | 6 Registrar pasajero")
            print("7 Fila de abordaje | 8 Abordar siguiente | 9 Asignar tripulante")
            print("10 Gestionar equipaje | 11 Finalizar vuelo | 12 Reportes")
            print("13 Vuelos finalizados | 0 Salir")
            op = input("Selecciona: ").strip()
            if op == "1": self.puertas.mostrar()
            elif op == "2": self.registrar_vuelo()
            elif op == "3": self.vuelos_activos.recorrer_adelante()
            elif op == "4": self.vuelos_activos.recorrer_atras()
            elif op == "5":
                cod = input("Código: ").strip().upper()
                print(self.vuelos_activos.buscar(cod) or self.vuelos_finalizados.buscar(cod) or "No encontrado.")
            elif op == "6": self.registrar_pasajero()
            elif op == "7": self.fila_abordaje.recorrer()
            elif op == "8": self.abordar()
            elif op == "9": print("Turno asignado:", self.tripulacion.siguiente_turno() or "Sin tripulación.")
            elif op == "10": self.equipaje()
            elif op == "11": self.finalizar_vuelo()
            elif op == "12": self.reportes()
            elif op == "13": self.vuelos_finalizados.recorrer()
            elif op == "0": print("Hasta pronto."); break
            else: print("Opción no válida.")

if __name__ == "__main__":
    try: SistemaAeropuerto().menu()
    except (KeyboardInterrupt, EOFError): print("\nPrograma finalizado.")
