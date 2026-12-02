from formato import *

class Reproductor:
    def __init__(self, biblioteca, loop = False):
        self.cancion_actual = None
        self.biblioteca = biblioteca
        self.loop = loop


    def mostrar_biblioteca(self):
        for x in self.biblioteca:
            print(stringCancion(x))

    def mostrar_lista_reproduccion(self):
        pass

    def agregar_a_cola(self):
        pass

    def agregar_a_siguiente(self):
        pass

    def alternar_aleatorio(self):
        pass

    def buscar_cancion(self, criterio, termino):
        pass

    def buscar_cancion(criterio, termino):
        pass

    def controlar_reproduccion(op):
        pass

    def gestionar_historial(op):
        pass

    def ordenar_canciones(criterio):
        pass