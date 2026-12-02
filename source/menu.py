
class MenuReproductor:
    def __init__(self, reproductor):
        self.reproductor = reproductor

    def mostrar_encabezado(self):
        print("\n" + "=" * 45)
        print("          LCC SOUNDS")
        print("=" * 45)
        actual = self.reproductor.cancion_actual
        if actual:
            print(f"▶ Reproduciendo: {actual}")
        else:
            print("⏹ Reproduciendo: Ninguna")
        print("-" * 45)

    def menu(self):
        while True:
            self.mostrar_encabezado()
            print("1.  Mostrar biblioteca")
            print("2.  Buscar canción")
            print("3.  Crear / Gestionar lista de reproducción")
            print("4.  Mostrar lista de reproducción")
            print("5.  Eliminar lista de reproducción")
            print("6.  Controles de reproducción")
            print("7.  Agregar a cola")
            print("8.  Agregar a siguiente ")
            print("9.  Favoritos")
            print("10. Historial")
            print("11. Ordenar canciones")
            print("12. Reproducción aleatoria ")
            print("0.  Salir")
            print("-" * 45)

            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                self.reproductor.mostrar_biblioteca()
            elif opcion == "2":
                self.submenu_busqueda()
            elif opcion == "3":
                self.submenu_gestionar_lista()
            elif opcion == "4":
                self.reproductor.mostrar_lista_reproduccion()
            elif opcion == "5":
                self.reproductor.eliminar_lista_reproduccion()
            elif opcion == "6":
                self.submenu_reproduccion()
            elif opcion == "7":
                self.reproductor.agregar_a_cola()
            elif opcion == "8":
                self.reproductor.agregar_a_siguiente()
            elif opcion == "9":
                self.submenu_favoritos()
            elif opcion == "10":
                self.submenu_historial()
            elif opcion == "11":
                self.submenu_ordenar()
            elif opcion == "12":
                self.reproductor.alternar_aleatorio()
            elif opcion == "0":
                print("Saliendo del reproductor.")
                break
            else:
                print("\n[!] Opción no válida. Intente de nuevo.")
                
    # --- SUBMENUS ---

    def submenu_busqueda(self):
        print("\n--- BUSCAR CANCIÓN (ABB) ---")
        print("1. Por nombre")
        print("2. Por artista")
        print("3. Por álbum")
        criterio = input("Seleccione criterio: ").strip()
        termino = input("Ingrese búsqueda: ").strip()
        self.reproductor.buscar_cancion(criterio, termino)

    def submenu_gestionar_lista(self):
        print("\n--- GESTIONAR LISTA DE REPRODUCCIÓN ---")
        print("1. Agregar canción")
        print("2. Eliminar canción")
        print("3. Cambiar orden de canciones")
        print("4. Cargar 10 canciones aleatorias por defecto")
        op = input("Seleccione opción: ").strip()
        self.reproductor.gestionar_lista(op) #TODO hacer esto dentro de menu (esta demasiado abstracto para reproductor)

    def submenu_reproduccion(self):
        print("\n--- CONTROLES DE REPRODUCCIÓN ---")
        print("1. Reproducir / Seleccionar canción de la lista")
        print("2. Siguiente canción")
        print("3. Canción anterior")
        print("4. Activar/Desactivar repetir lista")
        op = input("Seleccione opción: ").strip()
        self.reproductor.controlar_reproduccion(op) 

    def submenu_favoritos(self):
        print("\n--- FAVORITOS (CONJUNTO) ---")
        print("1. Agregar a favoritos")
        print("2. Eliminar de favoritos")
        print("3. Mostrar favoritos")
        print("4. Reproducir lista de favoritos")
        op = input("Seleccione opción: ").strip()
        self.reproductor.gestionar_favoritos(op) #TODO hacer esto dentro de menu (esta demasiado abstracto para reproductor)

    def submenu_historial(self):
        print("\n--- HISTORIAL (PILA) ---")
        print("1. Mostrar reproducidas recientemente")
        print("2. Consultar canción anterior")
        op = input("Seleccione opción: ").strip()
        self.reproductor.gestionar_historial(op) 

    def submenu_ordenar(self):
        print("\n--- ORDENAR BIBLIOTECA ---")
        print("1. Por nombre")
        print("2. Por artista")
        print("3. Por duración")
        criterio = input("Seleccione criterio: ").strip()
        self.reproductor.ordenar_canciones(criterio)