class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.ant = None
        self.sig = None

class ListaDoble:
    def __init__(self, dato):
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

  #parte de marc  
    def duracion_total_rec(self) -> int:
        def _sumar(nodo: Nodo | None) -> int:
            if nodo is None:
                return 0
            return nodo.dato.duracion + _sumar(nodo.sig)

        return _sumar(self.primero)

    def duracion_total_iter(self) -> int: 
        total = 0
        actual = self.primero

        while actual is not None:
            total += actual.dato.duracion
            actual = actual.sig

        return total

    def canciones_de(self, artista: str) -> list[str]:
        def _buscar(nodo: Nodo | None) -> list[str]:
            if nodo is None:
                return []
            resto = _buscar(nodo.sig)
            if nodo.dato.artista == artista:
                return [nodo.dato.id] + resto
            return resto

        return _buscar(self.primero)


    def invertir(self) -> None:
        def _invertir_nodo(nodo: Nodo | None) -> None:
            if nodo is None:
                return
            siguiente = nodo.sig
            nodo.ant, nodo.sig = nodo.sig, nodo.ant
            _invertir_nodo(siguiente)

        _invertir_nodo(self.primero)
        self.primero, self.ultimo = self.ultimo, self.primero

    def ordenar_insercion(self, clave) -> None:
        actual = self.primero.sig if self.primero is not None else None

        while actual is not None:
            siguiente = actual.sig
            anterior = actual.ant

            while anterior is not None and clave(anterior.dato) > clave(actual.dato):
                anterior = anterior.ant

            if anterior is not actual.ant:
                # Sacar el nodo de su posicion actual
                actual.ant.sig = actual.sig
                if actual.sig is not None:
                    actual.sig.ant = actual.ant
                else:
                    self.ultimo = actual.ant

                # Insertarlo al principio o despues del nodo adecuado
                if anterior is None:
                    actual.ant = None
                    actual.sig = self.primero
                    self.primero.ant = actual
                    self.primero = actual
                else:
                    actual.sig = anterior.sig
                    actual.ant = anterior
                    anterior.sig.ant = actual
                    anterior.sig = actual

            actual = siguiente

    def ordenar_merge(self, clave) -> None:

        def dividir_y_ordenar(inicio):
            if inicio is None or inicio.sig is None:
                return inicio

            lento = inicio
            rapido = inicio.sig

            while rapido is not None and rapido.sig is not None:
                lento = lento.sig
                rapido = rapido.sig.sig

            mitad = lento.sig
            lento.sig = None
            mitad.ant = None

            izquierda = dividir_y_ordenar(inicio)
            derecha = dividir_y_ordenar(mitad)

            return fusionar(izquierda, derecha)

        def fusionar(izquierda, derecha):
            primero = None
            ultimo = None

            while izquierda is not None or derecha is not None:
                if derecha is None or (
                    izquierda is not None and clave(izquierda.dato) <= clave(derecha.dato)
                ):
                    elegido = izquierda
                    izquierda = izquierda.sig
                else:
                    elegido = derecha
                    derecha = derecha.sig

                elegido.ant = ultimo
                elegido.sig = None

                if ultimo is None:
                    primero = elegido
                else:
                    ultimo.sig = elegido

                ultimo = elegido

            return primero

        self.primero = dividir_y_ordenar(self.primero)

        actual = self.primero
        self.ultimo = None
        actual = self.primero
        self.ultimo = None
        while actual is not None:
            self.ultimo = actual
            actual = actual.sig

        

#acaba parte de marc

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