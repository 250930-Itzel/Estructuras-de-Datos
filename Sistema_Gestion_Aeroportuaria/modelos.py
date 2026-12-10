"""Modelos del sistema aeroportuario."""
class Vuelo:
    def __init__(self, codigo, origen, destino, hora, prioridad, puerta):
        self.codigo, self.origen, self.destino = codigo, origen, destino
        self.hora, self.prioridad, self.puerta = hora, prioridad, puerta
        self.estado, self.pasajeros_abordados = "PROGRAMADO", 0
    def __str__(self):
        return f"{self.codigo} | {self.origen} -> {self.destino} | {self.hora} | Prioridad: {self.prioridad} | Puerta: {self.puerta} | {self.estado}"

class Pasajero:
    def __init__(self, identificacion, nombre, vuelo, asiento):
        self.identificacion, self.nombre = identificacion, nombre
        self.vuelo, self.asiento, self.estado = vuelo, asiento, "EN ESPERA"
    def __str__(self):
        return f"{self.identificacion} | {self.nombre} | Vuelo: {self.vuelo} | Asiento: {self.asiento} | {self.estado}"

class Tripulante:
    def __init__(self, identificacion, nombre, puesto):
        self.identificacion, self.nombre, self.puesto = identificacion, nombre, puesto
    def __str__(self):
        return f"{self.identificacion} | {self.nombre} | {self.puesto}"

class Equipaje:
    def __init__(self, etiqueta, pasajero, vuelo, descripcion):
        self.etiqueta, self.pasajero = etiqueta, pasajero
        self.vuelo, self.descripcion = vuelo, descripcion
    def __str__(self):
        return f"{self.etiqueta} | {self.pasajero} | Vuelo: {self.vuelo} | {self.descripcion}"
