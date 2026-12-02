class Cancion:
    def __init__(self, id_cancion, nombre, artista, album, genero, duracion):
        self.id = id_cancion
        self.nombre = nombre
        self.artista = artista
        self.album = album
        self.genero = genero
        self.duracion = duracion

    def __str__(self):
        return f"[{self.id}] {self.nombre} - {self.artista} | Álbum: {self.album} ({self.duracion}s)"

    def __eq__(self, other):
        if isinstance(other, Cancion):
            return self.id == other.id
        return False