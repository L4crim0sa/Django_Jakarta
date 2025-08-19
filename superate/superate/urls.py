# tu_proyecto/tu_proyecto/urls.py

from django.contrib import admin
from django.urls import path, include  # ¡Asegúrate de que 'include' esté importado!

urlpatterns = [
    # La ruta para el panel de administrador, que ya viene por defecto
    path('admin/', admin.site.urls),
    path('trivia/', include('trivia_app.urls')),
]
