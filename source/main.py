from reproductor import Reproductor
from menu import MenuReproductor

def main():
    try:
        app = Reproductor()
        interfaz = MenuReproductor(app)
        interfaz.menu()
    except KeyboardInterrupt:
        print("\n\nSaliendo de LCC SOUNDS...")


if __name__ == "__main__":
    main()