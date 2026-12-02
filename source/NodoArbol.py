from FilaNodos import Fila
from ListaDoblemente import ListaDoblemente


class Nodo:
    def __init__(self, clave, cancion):
        self.clave = str(clave).lower().strip()  # Atributo de búsqueda (nombre, artista o álbum)
        self.cancion = cancion                   
        self.izquierdo = None
        self.derecho = None

    def get_dato(self):
            return self.dato

    def set_dato(self,x):
        self.dato = x

    def get_siguiente(self):
        return self.siguiente

    def set_siguiente(self, siguiente):
        self.siguiente = siguiente


class ArbolBinario:
    def __init__(self):
        self.raiz = None

    def esta_vacio(self):
        return self.raiz is None

    def insertar(self, clave, cancion):
        if self.esta_vacio():
            self.raiz = Nodo(clave, cancion)
        else:
            self._insertar_recursivo(self.raiz, clave, cancion)

    def _insertar_recursivo(self, nodo_actual, clave, cancion):
        clave_norm = str(clave).lower().strip()
        if clave_norm < nodo_actual.clave:
            if nodo_actual.izquierdo is None:
                nodo_actual.izquierdo = Nodo(clave_norm, cancion)
            else:
                self._insertar_recursivo(nodo_actual.izquierdo, clave_norm, cancion)
        else:
            # Regla de colisión (>=): claves mayores o iguales van al subárbol derecho
            if nodo_actual.derecho is None:
                nodo_actual.derecho = Nodo(clave_norm, cancion)
            else:
                self._insertar_recursivo(nodo_actual.derecho, clave_norm, cancion)

    def buscar(self, clave):
        """Retorna una ListaDoblemente con TODAS las canciones que coincidan con la clave."""
        resultados = ListaDoblemente()
        clave_norm = str(clave).lower().strip()
        self._buscar_recursivo(self.raiz, clave_norm, resultados)
        return resultados

    def _buscar_recursivo(self, nodo_actual, clave_norm, resultados):
        if nodo_actual is None:
            return

        if clave_norm == nodo_actual.clave:
            resultados.agregar_final(nodo_actual.cancion)
            # Como los repetidos se insertan a la derecha, seguimos buscando en el subárbol derecho
            self._buscar_recursivo(nodo_actual.derecho, clave_norm, resultados)
        elif clave_norm < nodo_actual.clave:
            self._buscar_recursivo(nodo_actual.izquierdo, clave_norm, resultados)
        else:
            self._buscar_recursivo(nodo_actual.derecho, clave_norm, resultados)

    def recorrido_por_niveles(self):
        if self.esta_vacio():
            return
        cola = Fila()
        cola.enqueue(self.raiz)
        while not cola.is_empty():
            nodo_actual = cola.dequeue()
            print(nodo_actual.cancion)
            if nodo_actual.izquierdo is not None:
                cola.enqueue(nodo_actual.izquierdo)
            if nodo_actual.derecho is not None:
                cola.enqueue(nodo_actual.derecho)