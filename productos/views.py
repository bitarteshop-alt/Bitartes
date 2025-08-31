from django.shortcuts import render
from .models import Camiseta

def lista_camisetas(request):
    camisetas = Camiseta.objects.all()
    return render(request, 'productos/lista_camisetas.html', {'camisetas': camisetas})

from django.shortcuts import render
from .models import Camiseta

def lista_camisetas(request):
    camisetas = Camiseta.objects.all()
    return render(request, 'lista_camisetas.html', {'camisetas': camisetas})

