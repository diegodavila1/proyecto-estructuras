from ClassFila import Cola

class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izquierdo = None  
        self.derecho = None    

class ArbolBinario:
    def __init__(self):
        self.raiz = None

    def esta_vacio(self):
        return self.raiz is None

    def insertar(self, valor):
        if self.esta_vacio():
            self.raiz = Nodo(valor)
        else:
            self._insertar_recursivo(self.raiz, valor)

    def _insertar_recursivo(self, nodo_actual, valor):
        if valor < nodo_actual.valor:
            if nodo_actual.izquierdo is None:
                nodo_actual.izquierdo = Nodo(valor)
            else:
                self._insertar_recursivo(nodo_actual.izquierdo, valor)
        elif valor > nodo_actual.valor:
            if nodo_actual.derecho is None:
                nodo_actual.derecho = Nodo(valor)
            else:
                self._insertar_recursivo(nodo_actual.derecho, valor)

    def buscar(self, valor):
        return self._buscar_recursivo(self.raiz, valor)

    def _buscar_recursivo(self, nodo_actual, valor):
        if nodo_actual is None:
            return False
        if valor == nodo_actual.valor:
            return True
        elif valor < nodo_actual.valor:
            return self._buscar_recursivo(nodo_actual.izquierdo, valor)
        else:
            return self._buscar_recursivo(nodo_actual.derecho, valor)

    def preorden(self):
        print("Preorden:", end=" ")
        self._preorden_recursivo(self.raiz)
        print()

    def _preorden_recursivo(self, nodo):
        if nodo is not None:
            print(nodo.valor, end=" ")
            self._preorden_recursivo(nodo.izquierdo)
            self._preorden_recursivo(nodo.derecho)

    def inorden(self):
        print("Inorden:", end=" ")
        self._inorden_recursivo(self.raiz)
        print()

    def _inorden_recursivo(self, nodo):
        if nodo is not None:
            self._inorden_recursivo(nodo.izquierdo)
            print(nodo.valor, end=" ")
            self._inorden_recursivo(nodo.derecho)

    def postorden(self):
        print("Postorden:", end=" ")
        self._postorden_recursivo(self.raiz)
        print()

    def _postorden_recursivo(self, nodo):
        if nodo is not None:
            self._postorden_recursivo(nodo.izquierdo)
            self._postorden_recursivo(nodo.derecho)
            print(nodo.valor, end=" ")

    def recorrido_por_niveles(self):
        print("Niveles:", end=" ")
        if self.esta_vacio():
            print()
            return

        cola = Cola()
        cola.enqueue(self.raiz)

        while not cola.is_empty():
            nodo_actual = cola.dequeue()
            print(nodo_actual.valor, end=" ")

            if nodo_actual.izquierdo is not None:
                cola.enqueue(nodo_actual.izquierdo)
            if nodo_actual.derecho is not None:
                cola.enqueue(nodo_actual.derecho)


# ==============================================================================
print("\n")

print("--- ARBOL DE LA FIGURA (A a G) ---")
arbol_figura = ArbolBinario()
arbol_figura.raiz = Nodo("A")
arbol_figura.raiz.izquierdo = Nodo("B")
arbol_figura.raiz.derecho = Nodo("C")
arbol_figura.raiz.izquierdo.izquierdo = Nodo("D")
arbol_figura.raiz.izquierdo.derecho = Nodo("E")
arbol_figura.raiz.derecho.izquierdo = Nodo("F")
arbol_figura.raiz.derecho.derecho = Nodo("G")


arbol_figura.preorden()
arbol_figura.inorden()
arbol_figura.postorden()
arbol_figura.recorrido_por_niveles()

print("\n")


print("\n--- ARBOL VACIO ---")
arbol_vacio = ArbolBinario()
print(f"¿Esta vacio? {arbol_vacio.esta_vacio()}")
arbol_vacio.preorden()

print("\n")

print("\n--- NODO CON UN SOLO HIJO ---")
arbol_un_hijo = ArbolBinario()
arbol_un_hijo.insertar(10)
arbol_un_hijo.insertar(5) # Solo hijo izquierdo
arbol_un_hijo.recorrido_por_niveles()

