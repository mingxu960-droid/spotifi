def cambiar_duracion(segundos: int) -> str:
    """Devuelve la duración en formato minuto : ssegundo segundo."""
    if segundos >= 3600:
        horas = segundos//3600
        minutos= (segundos % 3600)//60
        segs=segundos %60
        return f"{horas}:{minutos:02d}:{segs:02d}"
    minutos = segundos // 60
    segs = segundos % 60
    return f"{minutos}:{segs:02d}"


class Cancion:
    @staticmethod
    def formatear_duracion(segundos: int) -> str:
        return cambiar_duracion(segundos)

    """Representa una canción con su id, título, artista y duración en segundos."""
    def __init__(self, id: str, titulo: str, artista: str, duracion: int):
        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion

    def __str__(self) -> str:
        duracion_texto = cambiar_duracion(self.duracion)
        return f"{self.id} {self.titulo} - {self.artista} ({duracion_texto})" 


        
