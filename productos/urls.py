from django.urls import path
from . import views

urlpatterns = [
    path('camisetas/', views.lista_camisetas, name='lista_camisetas'),
]
