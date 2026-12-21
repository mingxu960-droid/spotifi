from estructuras import ListaDoble, Pila, Cola
from algoritmos import busqueda_binaria_iter
from cancion import Cancion


class Reproductor:
    """Gestiona la lista de reproducción y los comandos del usuario."""

    def __init__(self, catalogo: list):
        self.catalogo = catalogo
        self.lista = ListaDoble()
        self.actual = None
        self.historial = Pila()
        self.deshacer = Pila()
        self.peticiones = Cola()

    def _buscar_catalogo(self, id_cancion):
        return busqueda_binaria_iter(self.catalogo, id_cancion)

    def _sonar(self, nodo):
        self.actual = nodo
        self.historial.apilar(nodo.dato)
        print("Sonando:", nodo.dato)

    def _agregar(self, id_cancion, insertar=False):
        cancion = self._buscar_catalogo(id_cancion)
        if cancion is None:
            print(f"Error: {id_cancion} no existe en el catálogo")
            return

        if self.lista.es_vacia():
            self.actual = self.lista.insertar_final(cancion)
        elif insertar:
            self.lista.insertar_despues(self.actual, cancion)
            print("Insertada tras la actual:", cancion)
            return
        else:
            self.lista.insertar_final(cancion)

        if insertar:
            print("Insertada tras la actual:", cancion)
        else:
            print("Añadida:", cancion)

    def _eliminar(self):
        if self.actual is None:
            print("Lista vacía")
            return
        eliminado = self.actual
        posicion = self.lista.indice(eliminado)
        siguiente, anterior = eliminado.sig, eliminado.ant
        self.deshacer.apilar((eliminado.dato, posicion))
        self.lista.eliminar(eliminado)
        print("Eliminada:", eliminado.dato)
        if siguiente is not None:
            self._sonar(siguiente)
        elif anterior is not None:
            self._sonar(anterior)
        else:
            self.actual = None
            print("Lista vacía")

    def _deshacer(self):
        if self.deshacer.es_vacia():
            print("Nada que deshacer")
            return
        cancion, posicion = self.deshacer.desapilar()
        if posicion > len(self.lista):
            posicion = len(self.lista)
        nodo = self.lista.insertar_en(posicion, cancion)
        if self.actual is None:
            self.actual = nodo
        print(f"Restaurada: {cancion} en posición {posicion + 1}")

    def _mostrar(self):
        if self.lista.es_vacia():
            print("(lista vacía)")
            return
        print(f"Lista ({len(self.lista)} canciones):")
        nodo = self.lista.primero
        posicion = 1
        while nodo is not None:
            marca = "*" if nodo is self.actual else " "
            print(f"{marca} {posicion}. {nodo.dato}")
            nodo = nodo.sig
            posicion += 1

    def _historial(self, cantidad):
        auxiliar = Pila()
        ids = []
        while not self.historial.es_vacia() and len(ids) < cantidad:
            cancion = self.historial.desapilar()
            auxiliar.apilar(cancion)
            ids.append(cancion.id)
        while not auxiliar.es_vacia():
            self.historial.apilar(auxiliar.desapilar())
        print(f"Historial (últimas {len(ids)}): " + ", ".join(ids))

    def ejecutar(self, linea: str) -> None:
        linea = linea.strip()
        if not linea:
            return
        print("> " + linea)
        partes = linea.split(maxsplit=1)
        comando = partes[0].upper()
        argumento = partes[1].strip() if len(partes) > 1 else ""

        try:
            if comando == "AGREGAR":
                self._agregar(argumento) if argumento else print("Error: falta el id de la canción")
            elif comando == "INSERTAR":
                self._agregar(argumento, True) if argumento else print("Error: falta el id de la canción")
            elif comando == "SIGUIENTE":
                if self.actual is None:
                    print("Lista vacía")
                elif self.actual.sig is None:
                    print("Fin de la lista. Sigue sonando:", self.actual.dato)
                else:
                    self._sonar(self.actual.sig)
            elif comando == "ANTERIOR":
                if self.actual is None:
                    print("Lista vacía")
                elif self.actual.ant is None:
                    print("Inicio de la lista. Sigue sonando:", self.actual.dato)
                else:
                    self._sonar(self.actual.ant)
            elif comando == "ELIMINAR":
                self._eliminar()
            elif comando == "DESHACER":
                self._deshacer()
            elif comando == "IR_A":
                nodo = self.lista.buscar(argumento) if argumento else None
                if nodo is None:
                    print(argumento + " no está en la lista")
                else:
                    self._sonar(nodo)
            elif comando == "PEDIR":
                if not argumento:
                    print("Error: falta el id de la canción")
                elif self._buscar_catalogo(argumento) is None:
                    print(f"Error: {argumento} no existe en el catálogo")
                else:
                    self.peticiones.encolar(argumento)
                    print(f"Petición registrada: {argumento} (en cola: {len(self.peticiones)})")
            elif comando == "PROCESAR":
                cantidad = 0
                while not self.peticiones.es_vacia():
                    cancion = self._buscar_catalogo(self.peticiones.desencolar())
                    if self.lista.es_vacia():
                        self.actual = self.lista.insertar_final(cancion)
                    else:
                        self.lista.insertar_final(cancion)
                    cantidad += 1
                print(f"Procesadas {cantidad} peticiones")
            elif comando == "BUSCAR_ARTISTA":
                if not argumento:
                    print("Error: falta el nombre del artista")
                else:
                    ids = self.lista.canciones_de(argumento)
                    if ids:
                        print(f"Canciones de {argumento}: " + ", ".join(ids))
                    else:
                        print(f"Ninguna canción de {argumento}")
            elif comando == "DURACION":
                total = self.lista.duracion_total_rec()
                print(f"Duración total: {Cancion.formatear_duracion(total)} ({len(self.lista)} canciones)")
            elif comando == "ORDENAR":
                opciones = argumento.split()
                if len(opciones) != 2:
                    print("Error: formato ORDENAR campo algoritmo")
                else:
                    campo, algoritmo = opciones[0].lower(), opciones[1].upper()
                    claves = {"titulo": lambda c: c.titulo, "artista": lambda c: c.artista,
                              "duracion": lambda c: c.duracion}
                    if campo not in claves or algoritmo not in ("INSERCION", "MERGE"):
                        print("Error: campo o algoritmo no válido")
                    else:
                        if algoritmo == "INSERCION":
                            self.lista.ordenar_insercion(claves[campo])
                        else:
                            self.lista.ordenar_merge(claves[campo])
                        print(f"Lista ordenada por {campo} ({algoritmo})")
            elif comando == "INVERTIR":
                self.lista.invertir()
                print("Lista invertida")
            elif comando == "HISTORIAL":
                try:
                    cantidad = int(argumento)
                    if cantidad < 0:
                        raise ValueError
                    self._historial(cantidad)
                except ValueError:
                    print("Error: HISTORIAL necesita un número entero positivo")
            elif comando == "MOSTRAR":
                self._mostrar()
            else:
                print(f"Comando desconocido: {partes[0]}")
        except (IndexError, ValueError, AttributeError):
            print("Error: no se ha podido ejecutar el comando")
