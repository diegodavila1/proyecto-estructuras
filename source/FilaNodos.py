from Nodo import Nodo

class Fila(): # FIFO (First In, First Out)
    def __init__(self):
        self.frente = None  
        self.final = None   
        self.contador = 0

    def empty(self):
        return self.frente is None

    def is_empty(self):
        return self.empty()

    def size(self):
        return self.contador

    def enqueue(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.empty():
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            nuevo_nodo.siguiente = self.frente
            self.frente = nuevo_nodo
        self.contador += 1

    def enqueue_front(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.empty():
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            nuevo_nodo.siguiente = None
            miNodo = self.frente
            for i in range(self.contador):
                miNodo = miNodo.get_siguiente()
            miNodo.set_siguiente(nuevo_nodo)

        self.contador += 1

    def dequeue(self):
        if not self.empty():
            aux = self.frente.dato
            self.frente = self.frente.siguiente
            self.contador -= 1
            
            if self.frente is None:
                self.final = None    
            return aux

    def front(self):
        if not self.empty():
            return self.frente.dato
