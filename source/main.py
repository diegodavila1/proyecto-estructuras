from reproductor import Reproductor
from menu import MenuReproductor

if __name__ == "__main__":
    app_reproductor = Reproductor()
    interfaz = MenuReproductor(app_reproductor)
    interfaz.menu()