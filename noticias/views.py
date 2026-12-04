from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Articulo

def inicio(request):
    articulos = Articulo.objects.all().order_by('-fecha_publicacion')
    return render(request, 'noticias/index.html', {'datos': articulos})

@login_required
def ruta_secreta(request):
    return render(request, 'noticias/secreta.html')