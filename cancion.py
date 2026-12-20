def cambiar_duracion(segundos: int) -> str:
    """Devuelve la duración en formato minuto : ssegundo segundo."""
    minutos = segundos // 60
    segs = segundos % 60
    return f"{minutos}:{segs:02d}"
class Cancion:
    """Representa una canción con su id, título, artista y duración en segundos."""
    def __init__(self, id: str, titulo: str, artista: str, duracion: int):
        self.id = id
        self.titulo = titulo
        self.artista = artista
        self.duracion = duracion

    def __str__(self) -> str:
        duracion_texto = cambiar_duracion(self.duracion)
        return f"{self.id} {self.titulo} - {self.artista} ({duracion_texto})" 


        
