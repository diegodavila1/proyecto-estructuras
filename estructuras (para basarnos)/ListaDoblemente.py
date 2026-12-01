from NodoDoblemente import Nodo

class ListaDoblemente(): 
    def __init__(self):
        self.frente = None  
        self.final = None   
        self.contador = 0

    def empty(self):
        return self.frente is None

    def size(self):
        return self.contador

    #  Agregar un nodo al inicio
    def agregar_inicio(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.empty():
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            nuevo_nodo.set_siguiente(self.frente)
            self.frente.set_anterior(nuevo_nodo)
            self.frente = nuevo_nodo
        self.contador += 1

    #  Agregar un nodo al final ( antiguo enqueue)
    def agregar_final(self, dato):
        nuevo_nodo = Nodo(dato)
        if self.empty():
            self.frente = nuevo_nodo
            self.final = nuevo_nodo
        else:
            self.final.set_siguiente(nuevo_nodo)
            nuevo_nodo.set_anterior(self.final)
            self.final = nuevo_nodo
        self.contador += 1

    #  Mostrar elementos de izquierda a derecha
    def mostrar_izq_der(self):
        if self.empty():
            return "La lista esta vacia"
        
        elementos = []
        actual = self.frente
        
        while actual is not None:
            elementos.append(str(actual.get_dato()))
            actual = actual.get_siguiente()
        return "[" + " -> ".join(elementos) + "]"

    #  Mostrar elementos de derecha a izquierda
    def mostrar_der_izq(self):
        if self.empty():
            return "La lista está vacía"
            
        elementos = []
        actual = self.final
        while actual is not None:
            elementos.append(str(actual.get_dato()))
            actual = actual.get_anterior()
        return "[" + " -> ".join(elementos) + "]"

    #  Eliminar un nodo segun su valor
    def eliminar_valor(self, valor):
        if self.empty():
            return False

        actual = self.frente
        
        while actual is not None:
            if actual.get_dato() == valor:
                
                # Si es el unico nodo
                if self.frente == self.final:
                    self.frente = None
                    self.final = None

                # Si es el primero
                elif actual == self.frente:
                    self.frente = actual.get_siguiente()
                    self.frente.set_anterior(None)

                # Si es el ultimo
                elif actual == self.final:
                    self.final = actual.get_anterior()
                    self.final.set_siguiente(None)

                # Si esta en el medio
                else:
                    nodo_previo = actual.get_anterior()
                    nodo_siguiente = actual.get_siguiente()
                    nodo_previo.set_siguiente(nodo_siguiente)
                    nodo_siguiente.set_anterior(nodo_previo)
                
                self.contador -= 1
                return True # Eliminado con exito
                
            actual = actual.get_siguiente()
            
        return False # No se encontro el valor

    def __str__(self):
        return self.mostrar_izq_der()



#--------------------------------------

if __name__ == "__main__":
    newList = ListaDoblemente()
    newList.agregar_final(10)
    newList.agregar_final(20)
    newList.agregar_inicio(5)
    newList.agregar_final(30)
    
    print(f"{newList}\n")

    newList.eliminar_valor(20)
    print(f"{newList}\n")
    print(newList.mostrar_der_izq())
    print(newList.mostrar_izq_der()) 




