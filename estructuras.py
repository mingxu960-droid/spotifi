class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.ant = None
        self.sig = None

class ListaDoble:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.n = 0
        
    def es_vacia(self) -> bool: 
        """devuelve un true si la lista enlazada esta vacia"""
        return self.n == 0

    def __len__(self) -> int: 
        return self.n
    
    def insertar_final(self, dato) -> Nodo: 
        nuevo_nodo= Nodo(dato)
        if self.es_vacia():
            self.primero= nuevo_nodo
            self.ultimo= nuevo_nodo
        else:
            nuevo_nodo.ant= self.ultimo
            self.ultimo.sig= nuevo_nodo
            self.ultimo= nuevo_nodo
        self.n += 1
        return nuevo_nodo

    
    def insertar_despues(self, nodo: Nodo, dato) -> Nodo: 
        if nodo is None:
            if self.es_vacia():
                return self.insertar_final(dato)
            raise ValueError("nodo no puede ser none si lista no esta vacia")

        nuevo_nodo= Nodo(dato)
        nuevo_nodo.ant= nodo
        nuevo_nodo.sig= nodo.sig
        if nodo.sig is None:      
            self.ultimo = nuevo_nodo
        else:                     
            nodo.sig.ant = nuevo_nodo

        nodo.sig = nuevo_nodo
        self.n += 1
        return nuevo_nodo




    def insertar_en(self, i: int, dato) -> Nodo: ...
    def eliminar(self, nodo: Nodo) -> None: ...
    def buscar(self, id: str) -> Nodo | None: ... # E1
    def indice(self, nodo: Nodo) -> int: ...
    def duracion_total_rec(self) -> int: ... # D1
    def duracion_total_iter(self) -> int: ... # D1 (comparación)
    def canciones_de(self, artista: str) -> list[str]: ... # D2
    def invertir(self) -> None: ... # D3
    def ordenar_insercion(self, clave) -> None: ... # F2
    def ordenar_merge(self, clave) -> None: ... # F3, D5
class Pila:
    def apilar(self, x) -> None: ...
    def desapilar(self): ... # IndexError si está vacía
    def cima(self): ...
    def es_vacia(self) -> bool: ...
class Cola:
    def encolar(self, x) -> None: ...
    def desencolar(self): ... # IndexError si está vacía
    def frente(self): ...
    def es_vacia(self) -> bool: ...
    def __len__(self) -> int: ...