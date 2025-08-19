from django.contrib import admin
from .models import Pregunta, Opcion, Puntaje

# Para poder ver y editar las opciones directamente desde la pregunta
class OpcionInline(admin.TabularInline):
    model = Opcion
    extra = 1 # Cuántos campos de opción vacíos mostrar

@admin.register(Pregunta)
class PreguntaAdmin(admin.ModelAdmin):
    inlines = [OpcionInline]

# Registramos los otros modelos para que aparezcan en el admin
admin.site.register(Puntaje)
