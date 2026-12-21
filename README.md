# ListaSonora

Reproductor de música por consola realizado en Python 3.10 o superior.

## Ejecución

Desde esta carpeta:

```bash
python main.py catalogo.csv comandos.txt
```

El catálogo utiliza CSV separado por punto y coma (`;`) y debe incluir las columnas `id`, `titulo`, `artista` y `duracion` (en segundos). El fichero de comandos contiene una instrucción por línea.

## Comandos disponibles

- `AGREGAR id` y `INSERTAR id`
- `SIGUIENTE`, `ANTERIOR`, `IR_A id`
- `ELIMINAR`, `DESHACER`
- `PEDIR id`, `PROCESAR`
- `BUSCAR_ARTISTA nombre`, `DURACION`
- `ORDENAR titulo|artista|duracion INSERCION|MERGE`
- `INVERTIR`, `HISTORIAL n`, `MOSTRAR`

Las estructuras enlazadas se encuentran en `estructuras.py`; el reproductor y el tratamiento de comandos están en `reproductor.py`.
