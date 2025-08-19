from django.db import models
from django.contrib.auth.models import User

# El modelo para cada Pregunta
class Pregunta(models.Model):
    texto = models.TextField(verbose_name="Texto de la Pregunta")

    def __str__(self):
        return self.texto

# El modelo para cada Opción de respuesta
class Opcion(models.Model):
    pregunta = models.ForeignKey(Pregunta, related_name='opciones', on_delete=models.CASCADE)
    texto = models.CharField(max_length=255, verbose_name="Texto de la Opción")
    es_correcta = models.BooleanField(default=False, verbose_name="¿Es la opción correcta?")

    def __str__(self):
        return f"{self.pregunta.texto[:30]}... -> {self.texto}"

# Un modelo para guardar el puntaje de cada jugador
class Puntaje(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    puntaje = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.usuario.username}: {self.puntaje} puntos"