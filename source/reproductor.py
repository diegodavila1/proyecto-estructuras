import random
from baseDeDatos import getBiblioteca
from cancion import Cancion
from ListaDoblemente import ListaDoblemente
from ListaDoblementeCiruclar import ListaCircularDoblemente
from FilaNodos import Fila
from PilaNodos import Pila
from NodoArbol import ArbolBinario
from conjunto import Conjunto
from ordenamiento import insertionSort_lista


class Reproductor:
    def __init__(self):
        self.biblioteca = ListaDoblemente()
        self.lista_reproduccion = ListaCircularDoblemente()
        self.cola_reproduccion = Fila()  # Funciona como Deque con enqueue + enqueue_front
        self.historial = Pila()

        self.cancion_actual = None
        self.nodo_actual_lista = None  
        self.repetir_lista = False
        self.modo_aleatorio = False

        self.abb_nombre = ArbolBinario()
        self.abb_artista = ArbolBinario()
        self.abb_album = ArbolBinario()

        self.favoritos = Conjunto()

        self.cargar_biblioteca()

      
    def cargar_biblioteca(self):
        datos = getBiblioteca()
        if datos:
            for fila in datos:
                nueva_cancion = Cancion(fila[0], fila[1], fila[2], fila[3], fila[4], fila[5])
                self.biblioteca.agregar_final(nueva_cancion)
                
                # usamos nueva_cancion para llenar los 3 arboles:
                self.abb_nombre.insertar(nueva_cancion.nombre, nueva_cancion)
                self.abb_artista.insertar(nueva_cancion.artista, nueva_cancion)
                self.abb_album.insertar(nueva_cancion.album, nueva_cancion)

            print(f"Se cargaron {self.biblioteca.size()} canciones a la biblioteca.")
        else:
            print("[!] No se pudieron cargar canciones de la base de datos.")

    def _buscar_en_biblioteca_por_id(self, id_buscado):
        actual = self.biblioteca.frente
        while actual is not None:
            cancion = actual.get_dato()
            if str(cancion.id) == str(id_buscado):
                return cancion
            actual = actual.get_siguiente()
        return None

    def _registrar_reproduccion(self, cancion):
        """Establece la canción actual y la apila en el historial (LIFO)."""
        if cancion is not None:
            self.cancion_actual = cancion
            self.historial.push(cancion)

    def buscar_cancion(self, criterio, termino):
        if criterio == "1":
            resultados = self.abb_nombre.buscar(termino)
        elif criterio == "2":
            resultados = self.abb_artista.buscar(termino)
        elif criterio == "3":
            resultados = self.abb_album.buscar(termino)
        else:
            print("[!] Criterio no válido.")
            return

        print(f"\n--- RESULTADOS DE BÚSQUEDA ('{termino}') ---")
        if resultados.empty():
            print("No se encontraron coincidencias.")
        else:
            actual = resultados.frente
            while actual is not None:
                print(actual.get_dato())
                actual = actual.get_siguiente()        

    # ==========================================
    # 1. BIBLIOTECA
    # ==========================================
    def mostrar_biblioteca(self):
        print("\n--- BIBLIOTECA DE CANCIONES ---")
        if self.biblioteca.empty():
            print("La biblioteca está vacía.")
            return

        actual = self.biblioteca.frente
        while actual is not None:
            print(actual.get_dato())
            actual = actual.get_siguiente()

    # ==========================================
    # 3 y 4. LISTA DE REPRODUCCIÓN (CIRCULAR DOBLE)
    # ==========================================
    def gestionar_lista(self, op):
        if op == "1":  # Agregar canción
            self.mostrar_biblioteca()
            id_c = input("ID de la canción a agregar: ").strip()
            cancion = self._buscar_en_biblioteca_por_id(id_c)
            if cancion:
                self.lista_reproduccion.agregar_final(cancion)
                print(f"[+] '{cancion.nombre}' agregada a la lista.")
            else:
                print("[!] ID no encontrado.")

        elif op == "2":  # Eliminar canción
            if self.lista_reproduccion.empty():
                print("[!] La lista de reproducción está vacía.")
                return
            self.mostrar_lista_reproduccion()
            id_c = input("ID de la canción a eliminar: ").strip()
            cancion = self._buscar_en_biblioteca_por_id(id_c)

            if cancion and self.lista_reproduccion.eliminar_valor(cancion):
                if self.nodo_actual_lista and self.nodo_actual_lista.get_dato() == cancion:
                    self.nodo_actual_lista = self.lista_reproduccion.frente
                print(f"[-] '{cancion.nombre}' eliminada de la lista.")

            else:
                print("[!] No se encontró esa canción en la lista.")

        elif op == "3":  # Cambiar orden (mover canción al inicio o al final)
            if self.lista_reproduccion.size() < 2:
                print("[!] Se necesitan al menos 2 canciones para reordenar.")
                return
            
            self.mostrar_lista_reproduccion()

            id_c = input("ID de la canción a mover: ").strip()
            cancion = self._buscar_en_biblioteca_por_id(id_c)

            if cancion and self.lista_reproduccion.eliminar_valor(cancion):
                pos = input("Mover al (1) Inicio o (2) Final: ").strip()
                if pos == "1":
                    self.lista_reproduccion.agregar_inicio(cancion)
                else:
                    self.lista_reproduccion.agregar_final(cancion)
                print("[*] Orden actualizado.")
            else:
                print("[!] Canción no encontrada en la lista.")

        elif op == "4":  # Cargar 10 canciones aleatorias por defecto
            if self.lista_reproduccion.size() == 0:
                self.cargar_10_aleatorias()
                return
            print("\nLista no esta vacia!")

    def cargar_10_aleatorias(self):

        total = self.biblioteca.size()

        if total == 0:
            print("[!] No hay canciones en la biblioteca.")
            return
        
        cantidad = 10 if total >= 10 else total
        agregadas = 0

        while agregadas < cantidad:
            pasos = random.randint(0, total - 1)
            actual = self.biblioteca.frente
            for _ in range(pasos):
                actual = actual.get_siguiente()
            cancion = actual.get_dato()
            
            # Evitar repetir en la carga automática
            if not self._esta_en_lista_reproduccion(cancion):
                self.lista_reproduccion.agregar_final(cancion)
                agregadas += 1
        print(f"[*] Se cargaron {agregadas} canciones aleatorias a la lista.")

    def _esta_en_lista_reproduccion(self, cancion):
        if self.lista_reproduccion.empty():
            return False
        actual = self.lista_reproduccion.frente

        while True:
            if actual.get_dato() == cancion:
                return True
            actual = actual.get_siguiente()
            if actual == self.lista_reproduccion.frente:
                break
        return False

    def mostrar_lista_reproduccion(self):
        print("\n--- LISTA DE REPRODUCCIÓN ---")
        if self.lista_reproduccion.empty():
            print("La lista está vacía.")
            return
        actual = self.lista_reproduccion.frente
        i = 1

        while True:
            marca = "▶ " if actual == self.nodo_actual_lista else "  "
            print(f"{marca}{i}. {actual.get_dato()}")
            actual = actual.get_siguiente()
            i += 1
            if actual == self.lista_reproduccion.frente:
                break

    def eliminar_lista_reproduccion(self):
        if self.lista_reproduccion.empty():
            print("[!] La lista de reproducción ya está vacía.")
            return
        confirmar = input("¿Seguro que deseas vaciar toda la lista de reproducción? (si/no): ").strip().lower()
        if confirmar == "si":
            self.lista_reproduccion = ListaCircularDoblemente()
            self.nodo_actual_lista = None
            self.cancion_actual = None
            print("[*] Lista de reproducción eliminada.")
        else:
            print("[*] Operación cancelada.")        

    # ==========================================
    # 5. CONTROLES DE REPRODUCCIÓN
    # ==========================================
    def controlar_reproduccion(self, op):
        # Si está vacía al intentar reproducir, carga 10 por defecto (Regla 2.2)
        if self.lista_reproduccion.empty() and op in ("1", "2", "3"):
            print("[*] Lista vacía. Cargando 10 canciones aleatorias...")
            self.cargar_10_aleatorias()

        if op == "1":  # Reproducir lista / seleccionar canción
            self.mostrar_lista_reproduccion()
            id_c = input("ID a reproducir (Enter para iniciar desde la primera): ").strip()
            if id_c == "":
                self.nodo_actual_lista = self.lista_reproduccion.frente
                self._registrar_reproduccion(self.nodo_actual_lista.get_dato())
            else:
                actual = self.lista_reproduccion.frente
                encontrado = False
                while True:
                    if str(actual.get_dato().id) == id_c:
                        self.nodo_actual_lista = actual
                        self._registrar_reproduccion(actual.get_dato())
                        encontrado = True
                        break
                    actual = actual.get_siguiente()
                    if actual == self.lista_reproduccion.frente:
                        break
                if not encontrado:
                    print("[!] Canción no encontrada en la lista.")

        elif op == "2":  # Siguiente canción (Prioridad: Cola/Deque -> Aleatorio -> Lista)
            if not self.cola_reproduccion.empty():
                siguiente_cola = self.cola_reproduccion.dequeue()
                self._registrar_reproduccion(siguiente_cola)
                print(f"[Cola] Reproduciendo siguiente: {siguiente_cola.nombre}")
                return

            if self.nodo_actual_lista is None:
                self.nodo_actual_lista = self.lista_reproduccion.frente
                self._registrar_reproduccion(self.nodo_actual_lista.get_dato())
                return

            if self.modo_aleatorio and self.lista_reproduccion.size() > 1:
                pasos = random.randint(1, self.lista_reproduccion.size() - 1)
                temp = self.nodo_actual_lista
                for _ in range(pasos):
                    temp = temp.get_siguiente()
                self.nodo_actual_lista = temp
                self._registrar_reproduccion(self.nodo_actual_lista.get_dato())
                return

            # Verificar si llegamos al final de la lista sin repetir activo
            if self.nodo_actual_lista == self.lista_reproduccion.final and not self.repetir_lista:
                print("[!] Fin de la lista de reproducción (modo repetir desactivado).")
                self.cancion_actual = None
                self.nodo_actual_lista = None
            else:
                self.nodo_actual_lista = self.nodo_actual_lista.get_siguiente()
                self._registrar_reproduccion(self.nodo_actual_lista.get_dato())
        elif op == "3":  # Canción anterior (aprovecha puntero anterior de ListaCircularDoblemente)
            if self.nodo_actual_lista is None:
                print("[!] No hay ninguna lista activa.")
                return
            if self.nodo_actual_lista == self.lista_reproduccion.frente and not self.repetir_lista:
                print("[!] Ya estás en la primera canción de la lista.")
            else:
                self.nodo_actual_lista = self.nodo_actual_lista.get_anterior()
                self._registrar_reproduccion(self.nodo_actual_lista.get_dato())

        elif op == "4":  # Activar/Desactivar repetir lista
            self.repetir_lista = not self.repetir_lista
            estado = "ACTIVADO" if self.repetir_lista else "DESACTIVADO"
            print(f"[*] Repetir lista: {estado}")

    # ==========================================
    # 6 y 7. COLA Y AGREGAR A SIGUIENTE (DEQUE)
    # ==========================================
    def agregar_a_cola(self):
        self.mostrar_biblioteca()
        id_c = input("ID de la canción para agregar al final de la cola: ").strip()
        cancion = self._buscar_en_biblioteca_por_id(id_c)
        if cancion:
            self.cola_reproduccion.enqueue(cancion)
            print(f"[+] '{cancion.nombre}' agregada a la cola.")
        else:
            print("[!] ID no encontrado.")

    def agregar_a_siguiente(self):
        self.mostrar_biblioteca()
        id_c = input("ID de la canción para reproducir INMEDIATAMENTE después: ").strip()
        cancion = self._buscar_en_biblioteca_por_id(id_c)
        if cancion:
            self.cola_reproduccion.enqueue_front(cancion)
            print(f"[⚡] '{cancion.nombre}' puesta al frente de la cola.")
        else:
            print("[!] ID no encontrado.")

    # ==========================================
    # 8. FAVORITOS (CONJUNTO)
    # ==========================================
    def gestionar_favoritos(self, op):
            if op == "1":  # Agregar a favoritos
                self.mostrar_biblioteca()
                id_c = input("ID de la canción a agregar a favoritos: ").strip()
                cancion = self._buscar_en_biblioteca_por_id(id_c)
                if cancion:
                    if self.favoritos.agregar(cancion):
                        print(f"[★] '{cancion.nombre}' agregada a favoritos.")
                    else:
                        print("[!] Esa canción ya está en favoritos (duplicado evitado).")
                else:
                    print("[!] ID no encontrado.")
    
            elif op == "2":  # Eliminar de favoritos
                if self.favoritos.empty():
                    print("[!] No tienes canciones en favoritos.")
                    return
                self.mostrar_favoritos()
                id_c = input("ID de la canción a eliminar: ").strip()
                cancion = self._buscar_en_biblioteca_por_id(id_c)
                if cancion and self.favoritos.eliminar(cancion):
                    print(f"[-] '{cancion.nombre}' eliminada de favoritos.")
                else:
                    print("[!] Canción no encontrada en favoritos.")
    
            elif op == "3":  # Mostrar favoritos
                self.mostrar_favoritos()
    
            elif op == "4":  # Reproducir lista de favoritos
                if self.favoritos.empty():
                    print("[!] No hay canciones en favoritos.")
                    return
                self.lista_reproduccion = ListaCircularDoblemente()
                actual = self.favoritos.elementos.frente
                while actual is not None:
                    self.lista_reproduccion.agregar_final(actual.get_dato())
                    actual = actual.get_siguiente()
                self.nodo_actual_lista = self.lista_reproduccion.frente
                self._registrar_reproduccion(self.nodo_actual_lista.get_dato())
                print("Reproduciendo lista de favoritos.")
    
    def mostrar_favoritos(self):
            print("\n--- MIS FAVORITOS ---")
            if self.favoritos.empty():
                print("La lista de favoritos esta vacia.")
                return
            actual = self.favoritos.elementos.frente
            while actual is not None:
                print(actual.get_dato())
                actual = actual.get_siguiente()        

    # ==========================================
    # 9. HISTORIAL (PILA)
    # ==========================================
    def gestionar_historial(self, op):
        if op == "1":  # Mostrar reproducidas recientemente (de arriba hacia abajo)
            print("\n--- HISTORIAL DE REPRODUCCION (Mas reciente primero) ---")
            if self.historial.empty():
                print("Aún no se ha reproducido ninguna canción.")
                return
            actual = self.historial.cima
            i = 1
            while actual is not None:
                print(f"{i}. {actual.dato}")
                actual = actual.siguiente
                i += 1

        elif op == "2":  # Consultar canción anterior en el historial
            if self.historial.size() < 2:
                print("[!] No hay una canción previa registrada en el historial.")
            else:
                # La cima es la actual; cima.siguiente es la anterior
                anterior = self.historial.cima.siguiente.dato
                print(f"Canción anterior en historial: {anterior}")


    # ==========================================
    # 10. ORDENAR CANCIONES (INSERTION SORT)
    # ==========================================
    def ordenar_canciones(self, criterio):
        if criterio not in ("1", "2", "3"):
            print("[!] Criterio inválido.")
            return
        ordenada = insertionSort_lista(self.biblioteca, criterio)
        print("\n--- BIBLIOTECA ORDENADA ---")
        actual = ordenada.frente
        while actual is not None:
            print(actual.get_dato())
            actual = actual.get_siguiente()

    # ==========================================
    # 11. REPRODUCCIÓN ALEATORIA
    # ==========================================
    def alternar_aleatorio(self):
        self.modo_aleatorio = not self.modo_aleatorio
        estado = "ACTIVADO" if self.modo_aleatorio else "DESACTIVADO"
        print(f" Modo aleatorio: {estado}")            