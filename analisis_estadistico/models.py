from django.db import models


class ConjuntoDatos(models.Model):
    nombre = models.CharField(max_length=200)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    tipo_datos = models.CharField(max_length=20, choices=[
        ('cualitativo', 'Cualitativo'),
        ('cuantitativo', 'Cuantitativo'),
    ])
    datos = models.TextField(help_text="Datos separados por comas o saltos de línea")
    
    class Meta:
        verbose_name = "Conjunto de Datos"
        verbose_name_plural = "Conjuntos de Datos"
        ordering = ['-fecha_creacion']
    
    def __str__(self):
        return f"{self.nombre} ({self.tipo_datos})"



