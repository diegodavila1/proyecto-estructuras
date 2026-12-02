from ListaDoblemente import ListaDoblemente


def _obtener_clave(cancion, criterio):
    if criterio == "1":
        return str(cancion.nombre).lower()
    elif criterio == "2":
        return str(cancion.artista).lower()
    elif criterio == "3":
        return cancion.duracion
    return str(cancion.id)


def insertionSort_lista(biblioteca, criterio):
    """Crea una copia en ListaDoblemente y la ordena con Insertion Sort por nodos."""
    copia = ListaDoblemente()
    actual = biblioteca.frente
    while actual is not None:
        copia.agregar_final(actual.get_dato())
        actual = actual.get_siguiente()

    if copia.size() <= 1:
        return copia

    i = copia.frente.get_siguiente()
    while i is not None:
        clave_cancion = i.get_dato()
        clave_valor = _obtener_clave(clave_cancion, criterio)
        j = i.get_anterior()

        while j is not None and _obtener_clave(j.get_dato(), criterio) > clave_valor:
            j.get_siguiente().set_dato(j.get_dato())
            j = j.get_anterior()

        if j is None:
            copia.frente.set_dato(clave_cancion)
        else:
            j.get_siguiente().set_dato(clave_cancion)

        i = i.get_siguiente()

    return copia