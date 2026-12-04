from django.contrib import admin
from .models import Articulo

@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ("titulo", "fecha_publicacion")
    search_fields = ("titulo", "cuerpo")