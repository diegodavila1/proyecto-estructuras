from NodoDoblementeCircular import NodoDC 

class ListaCircularDoblemente(): 
    def __init__(self):
        self.frente = None  
        self.final = None   
        self.contador = 0

    def empty(self):
        return self.frente is None

    def size(self):
        return self.contador

    # Agregar un nodo al inicio
    def agregar_inicio(self, dato):
        nuevo = NodoDC(dato)
        if self.empty():
            self.frente = self.final = nuevo

            # el unico nodo se apunta a si mismo en ambas direcciones
            nuevo.set_siguiente(nuevo)
            nuevo.set_anterior(nuevo)

        else:
            # Conectar el nuevo nodo
            nuevo.set_siguiente(self.frente)
            nuevo.set_anterior(self.final)

            # Actualizar los nodos existentes para cerrar el circulo
            self.frente.set_anterior(nuevo)
            self.final.set_siguiente(nuevo)

            # El nuevo nodo es el nuevo frente
            self.frente = nuevo
            
        self.contador += 1

    #  Agregar un nodo al final
    def agregar_final(self, dato):
        nuevo = NodoDC(dato)
        if self.empty():
            self.frente = self.final = nuevo
            nuevo.set_siguiente(nuevo)
            nuevo.set_anterior(nuevo)
        else:
            # Conectar el nuevo nodo
            nuevo.set_anterior(self.final)
            nuevo.set_siguiente(self.frente)

            # Actualizar los nodos existentes para cerrar el círculo
            self.final.set_siguiente(nuevo)
            self.frente.set_anterior(nuevo)

            # El nuevo nodo es el nuevo final
            self.final = nuevo
        self.contador += 1

    # Mostrar los elementos de izquierda a derecha
    def mostrar_izq_der(self):
        if self.empty():
            return "La lista está vacía"
        
        elementos = []
        actual = self.frente
        while True:
            elementos.append(str(actual.get_dato()))
            actual = actual.get_siguiente()
            if actual == self.frente: # Si dimos la vuelta, terminamos
                break
        return "[" + " -> ".join(elementos) + "]"

    #  Mostrar los elementos de derecha a izquierda
    def mostrar_der_izq(self):
        if self.empty():
            return "La lista está vacía"
            
        elementos = []
        actual = self.final

        while True:
            elementos.append(str(actual.get_dato()))
            actual = actual.get_anterior() # Caminamos hacia atras
            if actual == self.final: # Si dimos la vuelta, terminamos
                break
        return "[" + " -> ".join(elementos) + "]"

    #  Eliminar un nodo segun su valor
    def eliminar_valor(self, valor):
        if self.empty():
            return False

        actual = self.frente

        while True:
            if actual.get_dato() == valor:

                # Es el unico nodo en la lista circular
                if self.frente == self.final:
                    self.frente = None
                    self.final = None
                else:
                    
                    # Reconectar los vecinos para saltarse el nodo actual
                    nodo_previo = actual.get_anterior()
                    nodo_siguiente = actual.get_siguiente()
                    nodo_previo.set_siguiente(nodo_siguiente)
                    nodo_siguiente.set_anterior(nodo_previo)
                    
                    # Si el eliminado era el frente o el final, actualizar punteros
                    if actual == self.frente:
                        self.frente = nodo_siguiente
                    if actual == self.final:
                        self.final = nodo_previo
                        
                self.contador -= 1
                return True # Eliminado exitosamente
            
            actual = actual.get_siguiente()
            if actual == self.frente:
                break # Dimos la vuelta entera y no lo encontramos
                
        return False

    def __str__(self):
        return self.mostrar_izq_der()


# ==========================================

mi_lista = ListaCircularDoblemente()

mi_lista.agregar_final(10)
mi_lista.agregar_final(20)
mi_lista.agregar_inicio(5)
mi_lista.agregar_final(30)

print(f"Lista normal (Izq a Der): {mi_lista}")
print(f"Lista en reversa (Der a Izq): {mi_lista.mostrar_der_izq()}")

mi_lista.eliminar_valor(20)
print(f"Tras eliminar el 20: {mi_lista}")

# Comprobacion de que el circulo esta cerrado
print(f"El anterior al primero ({mi_lista.frente.get_dato()}) es: {mi_lista.frente.get_anterior().get_dato()} (Debe ser el último)")
print(f"El siguiente del ultimo ({mi_lista.final.get_dato()}) es: {mi_lista.final.get_siguiente().get_dato()} (Debe ser el primero)")