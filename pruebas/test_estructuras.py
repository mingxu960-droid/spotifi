import unittest

from cancion import Cancion
from estructuras import Cola, ListaDoble, Nodo, Pila


def _cancion(cid: str, duracion: int = 180) -> Cancion:
    return Cancion(cid, f"Titulo {cid}", f"Artista {cid}", duracion)


def _a_lista_ids(lista: ListaDoble) -> list[str]:
    ids = []
    actual = lista.primero
    while actual is not None:
        ids.append(actual.dato.id)
        actual = actual.sig
    return ids


def _a_lista_ids_inversa(lista: ListaDoble) -> list[str]:
    ids = []
    actual = lista.ultimo
    while actual is not None:
        ids.append(actual.dato.id)
        actual = actual.ant
    return ids


class TestListaDoble(unittest.TestCase):
    def test_lista_vacia_inicial(self):
        lista = ListaDoble()
        assert lista.es_vacia() is True
        assert len(lista) == 0
        assert lista.primero is None
        assert lista.ultimo is None

    def test_insertar_despues_casos_borde(self):
        lista = ListaDoble()

        # 1. Lista vacía (nodo=None)
        n1 = lista.insertar_despues(None, _cancion("C001"))
        assert len(lista) == 1
        assert lista.primero is n1
        assert lista.ultimo is n1
        assert n1.ant is None
        assert n1.sig is None

        # Lista no vacía con nodo=None debe lanzar ValueError
        try:
            lista.insertar_despues(None, _cancion("C999"))
            assert False, "Debía lanzar ValueError"
        except ValueError:
            pass

        # 2. Insertar después del último
        n3 = lista.insertar_despues(n1, _cancion("C003"))
        assert lista.ultimo is n3
        assert _a_lista_ids(lista) == ["C001", "C003"]
        assert _a_lista_ids_inversa(lista) == ["C003", "C001"]

        # 3. Insertar en medio
        n2 = lista.insertar_despues(n1, _cancion("C002"))
        assert len(lista) == 3
        assert _a_lista_ids(lista) == ["C001", "C002", "C003"]
        assert _a_lista_ids_inversa(lista) == ["C003", "C002", "C001"]
        assert n1.sig is n2
        assert n2.ant is n1
        assert n2.sig is n3
        assert n3.ant is n2

    def test_eliminar_cuatro_casos_borde(self):
        # 1. Único nodo de la lista
        lista = ListaDoble()
        unico = lista.insertar_final(_cancion("C001"))
        lista.eliminar(unico)
        assert lista.es_vacia() is True
        assert lista.primero is None
        assert lista.ultimo is None
        assert unico.ant is None
        assert unico.sig is None

        # Lista de 4 elementos: C001, C002, C003, C004
        n1 = lista.insertar_final(_cancion("C001"))
        n2 = lista.insertar_final(_cancion("C002"))
        n3 = lista.insertar_final(_cancion("C003"))
        n4 = lista.insertar_final(_cancion("C004"))

        # 2. Eliminar nodo del medio (n2)
        lista.eliminar(n2)
        assert n2.ant is None and n2.sig is None
        assert _a_lista_ids(lista) == ["C001", "C003", "C004"]
        assert _a_lista_ids_inversa(lista) == ["C004", "C003", "C001"]

        # 3. Eliminar el primero (n1)
        lista.eliminar(n1)
        assert lista.primero is n3
        assert n3.ant is None
        assert n1.ant is None and n1.sig is None
        assert _a_lista_ids(lista) == ["C003", "C004"]

        # 4. Eliminar el último (n4)
        lista.eliminar(n4)
        assert lista.ultimo is n3
        assert n3.sig is None
        assert n4.ant is None and n4.sig is None
        assert _a_lista_ids(lista) == ["C003"]
        assert len(lista) == 1

        try:
            lista.eliminar(None)
            assert False, "Debía lanzar ValueError"
        except ValueError:
            pass

    def test_insertar_en_buscar_e_indice(self):
        lista = ListaDoble()
        lista.insertar_en(0, _cancion("C002"))
        lista.insertar_en(0, _cancion("C001"))
        lista.insertar_en(2, _cancion("C004"))
        n3 = lista.insertar_en(2, _cancion("C003"))
        assert _a_lista_ids(lista) == ["C001", "C002", "C003", "C004"]
        assert _a_lista_ids_inversa(lista) == ["C004", "C003", "C002", "C001"]

        for pos_mala in (-1, 5):
            try:
                lista.insertar_en(pos_mala, _cancion("C999"))
                assert False, "Debía lanzar IndexError"
            except IndexError:
                pass

        assert lista.buscar("C003") is n3
        assert lista.buscar("C999") is None
        assert lista.indice(n3) == 2

        try:
            lista.indice(Nodo(_cancion("C000")))
            assert False, "Debía lanzar ValueError"
        except ValueError:
            pass


class TestPila(unittest.TestCase):
    def test_pila_vacia_y_lifo(self):
        pila = Pila()
        assert pila.es_vacia() is True

        try:
            pila.desapilar()
            assert False, "Debía lanzar IndexError"
        except IndexError:
            pass

        try:
            pila.cima()
            assert False, "Debía lanzar IndexError"
        except IndexError:
            pass

        pila.apilar("A")
        pila.apilar("B")
        assert pila.es_vacia() is False
        assert pila.cima() == "B"
        assert pila.desapilar() == "B"
        assert pila.desapilar() == "A"
        assert pila.es_vacia() is True


class TestCola(unittest.TestCase):
    def test_cola_vacia_fifo_y_ultimo_elemento(self):
        cola = Cola()
        assert cola.es_vacia() is True
        assert len(cola) == 0

        try:
            cola.desencolar()
            assert False, "Debía lanzar IndexError"
        except IndexError:
            pass

        try:
            cola.frente()
            assert False, "Debía lanzar IndexError"
        except IndexError:
            pass

        # Encolar en cola vacía y desencolar el último elemento
        cola.encolar("P1")
        assert len(cola) == 1
        assert cola.frente() == "P1"
        assert cola.desencolar() == "P1"
        assert cola.es_vacia() is True
        assert len(cola) == 0
        assert cola.primero is None
        assert cola.ultimo is None

        # Reutilización tras vaciar y orden FIFO
        cola.encolar("P2")
        cola.encolar("P3")
        assert len(cola) == 2
        assert cola.frente() == "P2"
        assert cola.desencolar() == "P2"
        assert cola.desencolar() == "P3"
        assert cola.es_vacia() is True


if __name__ == "__main__":
    unittest.main()