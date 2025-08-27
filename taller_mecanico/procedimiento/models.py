from django.db import models

class Procedimiento(models.Model):
    nombre = models.CharField(max_length=100)
    verificar = models.BooleanField(default=False)
    reparar = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre