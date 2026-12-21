def ordenar_insercion_array(v: list, clave) -> None: 
    for i in range(1, len(v)):
        actual = v[i]
        j = i - 1

        while j >= 0 and clave(v[j]) > clave(actual):
            v[j + 1] = v[j]
            j -= 1

        v[j + 1] = actual


def busqueda_secuencial(v: list, id: str):
    for elemento in v:
        if elemento.id == id:
            return elemento
    return None

def busqueda_binaria_iter(v: list, id: str): 
    inicio = 0
    fin = len(v) - 1

    while inicio <= fin:
        medio = (inicio + fin) // 2

        if v[medio].id == id:
            return v[medio]
        elif v[medio].id < id:
            inicio = medio + 1
        else:
            fin = medio - 1

    return None


def busqueda_binaria_rec(v: list, id: str, ini: int, fin: int): 
    if ini > fin:
        return None

    medio = (ini + fin) // 2

    if v[medio].id == id:
        return v[medio]
    elif v[medio].id < id:
        return busqueda_binaria_rec(v, id, medio + 1, fin)
    else:
        return busqueda_binaria_rec(v, id, ini, medio - 1)
