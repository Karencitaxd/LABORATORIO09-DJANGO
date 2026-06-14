from django.db import models


class Departamento(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre

class Actividad(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre
class Destino(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField()



    departamento = models.ForeignKey(
        Departamento,
        on_delete=models.CASCADE
    )
    actividades = models.ManyToManyField(
    Actividad
)
    def __str__(self):
        return self.nombre