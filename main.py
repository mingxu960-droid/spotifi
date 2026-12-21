import csv
import sys

from cancion import Cancion
from algoritmos import ordenar_insercion_array
from reproductor import Reproductor


def cargar_catalogo(ruta):
    """Carga el CSV y ordena las canciones por id mediante inserción."""
    canciones = []
    with open(ruta, "r", encoding="utf-8", newline="") as fichero:
        lector = csv.DictReader(fichero, delimiter=";")
        for fila in lector:
            canciones.append(Cancion(fila["id"].strip(), fila["titulo"].strip(),
                                     fila["artista"].strip(), int(fila["duracion"])))
    ordenar_insercion_array(canciones, lambda cancion: cancion.id)
    return canciones


def main():
    if len(sys.argv) != 3:
        print("Uso: python main.py catalogo.csv comandos.txt")
        return
    try:
        catalogo = cargar_catalogo(sys.argv[1])
        reproductor = Reproductor(catalogo)
        with open(sys.argv[2], "r", encoding="utf-8") as fichero:
            for linea in fichero:
                if linea.strip():
                    reproductor.ejecutar(linea)
    except FileNotFoundError as error:
        print("No se encuentra el fichero:", error.filename)
    except (KeyError, ValueError) as error:
        print("Error al leer el catálogo:", error)


if __name__ == "__main__":
    main()
