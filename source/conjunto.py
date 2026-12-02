from ListaDoblemente import ListaDoblemente

class Conjunto:
    def __init__(self):
        self.elementos = ListaDoblemente()

    def empty(self):
        return self.elementos.empty()

    def size(self):
        return self.elementos.size()

    def pertenece(self, cancion):
        actual = self.elementos.frente
        while actual is not None:
            if actual.get_dato().id == cancion.id:
                return True
            actual = actual.get_siguiente()
        return False

    def agregar(self, cancion):
        if not self.pertenece(cancion):
            self.elementos.agregar_final(cancion)
            return True
        return False

    def eliminar(self, cancion):
        if self.empty():
            return False
        actual = self.elementos.frente
        while actual is not None:
            if actual.get_dato().id == cancion.id:
                anterior = actual.get_anterior()
                siguiente = actual.get_siguiente()
                if anterior is not None:
                    anterior.set_siguiente(siguiente)
                else:
                    self.elementos.frente = siguiente
                if siguiente is not None:
                    siguiente.set_anterior(anterior)
                else:
                    self.elementos.final = anterior
                self.elementos.contador -= 1
                return True
            actual = actual.get_siguiente()
        return False