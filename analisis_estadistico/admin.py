from django.contrib import admin
from .models import ConjuntoDatos


@admin.register(ConjuntoDatos)
class ConjuntoDatosAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'tipo_datos', 'fecha_creacion']
    list_filter = ['tipo_datos', 'fecha_creacion']
    search_fields = ['nombre']



