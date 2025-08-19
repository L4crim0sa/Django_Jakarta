from django.urls import path
from .migrations import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('jugar/', views.jugar, name='jugar'),
    path('resultado/<int:pregunta_id>/', views.resultado_pregunta, name='resultado'),
    path('puntajes/', views.tabla_puntajes, name='puntajes'),
]