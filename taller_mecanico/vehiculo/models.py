from django.db import models

class Vehiculo(models.Model):
    patente = models.CharField(max_length=20, unique=True)
    modelo = models.CharField(max_length=100)
    año = models.PositiveIntegerField()
    dueño = models.CharField(max_length=100)

    def __str__(self):
        return self.patente