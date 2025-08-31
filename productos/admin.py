from django.contrib import admin
from .models import Camiseta

@admin.register(Camiseta)
class CamisetaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio', 'disponible')
    search_fields = ('nombre',)
    list_filter = ('disponible',)
