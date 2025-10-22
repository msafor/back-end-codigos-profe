from django.db import models

class TipoProducto(models.Model):
    nombre = models.CharField(max_length=40)

    def __str__(self):
        return self.nombre

class Producto(models.Model):
    nombre = models.CharField(max_length=40)
    stock = models.IntegerField()
    precio = models.IntegerField()
    tipoProducto = models.ForeignKey(TipoProducto, on_delete=models.CASCADE)