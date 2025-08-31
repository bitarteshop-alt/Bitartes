from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('productos.urls')),  # Aquí conectas las rutas de la app productos
]

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # tus otras rutas aquí...
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


