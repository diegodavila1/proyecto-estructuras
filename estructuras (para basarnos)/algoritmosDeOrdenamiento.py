# ---------------------------------------------------------
# ALGORITMOS DE ORDENAMIENTO
# ---------------------------------------------------------

def insertionSort(arreglo):
    # Ordena el arreglo de menor a mayor usando el metodo de insercion
    n = len(arreglo)
    for i in range(1, n):  # recorremos desde el segundo elemento
        clave = arreglo[i]
        j = i - 1
        # movemos los elementos mayores que "clave" una posicion a la derecha
        while j >= 0 and arreglo[j] > clave:
            arreglo[j + 1] = arreglo[j]
            j -= 1
        arreglo[j + 1] = clave
    return arreglo


def bubbleSort(arreglo):
    # Ordena comparando elementos adyacentes y los va intercambiando
    n = len(arreglo)
    for i in range(n):
        intercambio = False
        for j in range(0, n - i - 1):
            if arreglo[j] > arreglo[j + 1]:
                arreglo[j], arreglo[j + 1] = arreglo[j + 1], arreglo[j]
                intercambio = True
        if not intercambio:  # si ya no hubo intercambios, esta ordenado
            break
    return arreglo


def mezclar(izquierda, derecha):
    # Combina dos listas ya ordenadas en una sola ordenada
    resultado = []
    i = j = 0
    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] <= derecha[j]:
            resultado.append(izquierda[i])
            i += 1
        else:
            resultado.append(derecha[j])
            j += 1
    resultado.extend(izquierda[i:])
    resultado.extend(derecha[j:])
    return resultado


def mergeSort(arreglo):
    # Divide el arreglo a la mitad recursivamente y luego mezcla
    if len(arreglo) <= 1:
        return arreglo
    medio = len(arreglo) // 2
    izquierda = mergeSort(arreglo[:medio])
    derecha = mergeSort(arreglo[medio:])
    return mezclar(izquierda, derecha)


def quickSort(arreglo):
    # Elige un pivote y separa los elementos menores e iguales/mayores
    if len(arreglo) <= 1:
        return arreglo
    pivote = arreglo[len(arreglo) // 2]
    menores = [x for x in arreglo if x < pivote]
    iguales = [x for x in arreglo if x == pivote]
    mayores = [x for x in arreglo if x > pivote]
    return quickSort(menores) + iguales + quickSort(mayores)
