import psycopg2
import datetime

#CODIGO USADO PARA LA TAREA
from NodoArbolCanciones import ArbolBinario

class NodoCancion:
    def __init__(self, id_cancion, cancion, artista, duracion):
        self.id = id_cancion
        self.cancion = cancion
        self.artista = artista
        self.duracion = duracion  
        self.izquierdo = None     
        self.derecho = None       

def convertir_a_segundos(tiempo_crudo):

        # lo pasamos a string
        tiempo_str = str(tiempo_crudo)

        dt = datetime.datetime.strptime(tiempo_str, '%H:%M:%S')
        # Calculamos los segundos totales

        return dt.hour * 3600 + dt.minute * 60 + dt.second