from baseDeDatos import getBiblioteca
from cancion import Cancion
from ListaDoblemente import ListaDoblemente

class Reproductor:
    def __init__(self):
        self.biblioteca = ListaDoblemente()
        self.cancion_actual = None
        self.cargar_biblioteca()

    def cargar_biblioteca(self):
        datos = getBiblioteca()
        if datos:
            for fila in datos:
                nueva_cancion = Cancion(fila[0], fila[1], fila[2], fila[3], fila[4], fila[5])
                self.biblioteca.agregar_final(nueva_cancion)
            print(f"Se cargaron {self.biblioteca.size()} canciones a la biblioteca.")
        else:
            print("[!] No se pudieron cargar canciones de la base de datos.")

    def mostrar_biblioteca(self):
        print("\n--- BIBLIOTECA DE CANCIONES ---")
        if self.biblioteca.empty():
            print("La biblioteca está vacía.")
            return

        actual = self.biblioteca.frente
        while actual is not None:
            print(actual.get_dato())
            actual = actual.get_siguiente()