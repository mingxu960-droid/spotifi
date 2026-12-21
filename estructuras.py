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




    def insertar_en(self, i: int, dato) -> Nodo: 
        """comprobamos la psocion de i """
        if i<0 or i>self.n:
            raise IndexError("la posicion i esta fuera rango")

        if i == self.n:
            return self.insertar_final(dato)

        elif i == 0:
            nuevo_nodo = Nodo(dato)
            nuevo_nodo.sig= self.primero
            self.primero.ant= nuevo_nodo
            self.primero= nuevo_nodo
            self.n += 1
            return nuevo_nodo

        else:
            actual = self.primero
            posicion = 0
            while posicion < i - 1:
                actual = actual.sig
                posicion += 1
            return self.insertar_despues(actual, dato)



        
    def eliminar(self, nodo: Nodo) -> None: 
        
        if nodo is None:
            raise ValueError("No se puede eliminar un nodo None")

        # Caso 1: unico nodo de lista
        if nodo is self.primero and nodo is self.ultimo:
            self.primero = None
            self.ultimo = None

        # Caso 2: es el primero y hay mas nodos
        elif nodo is self.primero:
            self.primero = nodo.sig
            self.primero.ant = None

        # Caso 3: es el último y hay mas nodos
        elif nodo is self.ultimo:
            self.ultimo = nodo.ant
            self.ultimo.sig = None



        # Caso 4: esta en el medio
        else:
            nodo.ant.sig = nodo.sig
            nodo.sig.ant = nodo.ant

        nodo.ant = None
        nodo.sig = None
        self.n -= 1

    def buscar(self, id: str) -> Nodo | None:
        actual = self.primero
        while actual is not None:
            if actual.dato.id == id:
                return actual
            actual = actual.sig #es para avanzar
        return None


    
    def indice(self, nodo: Nodo) -> int:
        actual = self.primero
        posicion = 0
        while actual is not None:
            if actual is nodo:
                return posicion
            actual = actual.sig # es para avanzar 
            posicion += 1
        raise ValueError("El nodo no está en la lista")
    
    def duracion_total_rec(self) -> int: ... # D1

    def duracion_total_iter(self) -> int: ... # D1 (comparación)
    def canciones_de(self, artista: str) -> list[str]: ... # D2
    def invertir(self) -> None: ... # D3
    def ordenar_insercion(self, clave) -> None: ... # F2
    def ordenar_merge(self, clave) -> None: ... # F3, D5

class Pila:
    def __init__(self):
        self._cima = None
        self.n = 0
   
    def apilar(self, x) -> None: 
        nuevo_nodo = Nodo(x)
        nuevo_nodo.sig = self._cima
        self._cima = nuevo_nodo
        self.n += 1

    def desapilar(self):  # IndexError si está vacía
        if self._cima is None:
            raise IndexError("La pila está vacía")
        nodo = self._cima
        self._cima = nodo.sig
        nodo.sig = None
        self.n -= 1
        return nodo.dato
    
    def cima(self): 
        if self._cima is None:
            raise IndexError("La pila está vacía")
        return self._cima.dato
    
    def es_vacia(self) -> bool: 

        return self.n == 0
    
class Cola:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.n = 0
    def encolar(self, x):
        nuevo = Nodo(x)
        if self.primero is None:
            self.primero = nuevo
            self.ultimo = nuevo
            self.n += 1
        else:
            self.ultimo.sig = nuevo
            self.ultimo = nuevo
            self.n += 1
    def desencolar(self):
        if self.primero is None:
            raise IndexError("La cola esta vacia") # IndexError si está vacía     
        nodo = self.primero
        self.primero = nodo.sig      
        if self.primero is None:
            self.ultimo = None
        nodo.sig = None
        self.n -=1
        return nodo.dato
    
    def frente(self):
        if self.primero is None:
            raise IndexError("La cola está vacía")
        return self.primero.dato
        
    def es_vacia(self) -> bool: 
        if self.primero is None:
            return True
        else:
            return False
    def __len__(self) -> int:
        return self.n