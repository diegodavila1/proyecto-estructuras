from Nodo import Nodo

class Pila(): # LIFO (Last In, First Out)
    def __init__(self):
        self.cima = None  
        self.contador = 0

    def empty(self):
        return self.cima is None

    def is_empty(self):
        return self.empty()

    def size(self):
        return self.contador

    def push(self, dato):
        nuevo_nodo = Nodo(dato)
        nuevo_nodo.siguiente = self.cima
        self.cima = nuevo_nodo
        self.contador += 1

    def pop(self):
        if not self.empty():
            aux = self.cima.dato
            self.cima = self.cima.siguiente
            self.contador -= 1
            return aux
        return None
        
    def top(self):
        if not self.empty():
            return self.cima.dato
        return None