from menu import MenuReproductor
from estructuras.Reproductor import Reproductor
from baseDeDatos import getBiblioteca

miReproductor = Reproductor(getBiblioteca)

miMenu = MenuReproductor(miReproductor)

miMenu.menu()