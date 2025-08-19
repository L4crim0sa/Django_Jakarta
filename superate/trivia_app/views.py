from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Pregunta, Opcion, Puntaje

@login_required
def inicio(request):
    # Lógica para crear un puntaje si el usuario no tiene uno
    Puntaje.objects.get_or_create(usuario=request.user)
    return render(request, 'trivia_app/inicio.html')

@login_required
def jugar(request):
    # Lógica para obtener una pregunta aleatoria que el usuario no haya respondido
    # (Esto puede ser complejo, para empezar podemos simplemente tomar la primera)
    pregunta = Pregunta.objects.first()
    return render(request, 'trivia_app/jugar.html', {'pregunta': pregunta})

@login_required
def resultado_pregunta(request, pregunta_id):
    if request.method == 'POST':
        pregunta = Pregunta.objects.get(id=pregunta_id)
        opcion_seleccionada = Opcion.objects.get(id=request.POST['opcion'])
       
        # Verificar si la respuesta es correcta
        if opcion_seleccionada.es_correcta:
            puntaje = Puntaje.objects.get(usuario=request.user)
            puntaje.puntaje += 10 # Sumar 10 puntos
            puntaje.save()
            mensaje = "¡Respuesta correcta! +10 puntos"
        else:
            mensaje = "Respuesta incorrecta."
           
        # Redirigir a la siguiente pregunta o a la página de resultados
        return render(request, 'trivia_app/resultado.html', {'mensaje': mensaje})
   
    # Si no es POST, redirigir al inicio
    return redirect('inicio')

@login_required
def tabla_puntajes(request):
    puntajes = Puntaje.objects.order_by('-puntaje') # Ordenar de mayor a menor
    return render(request, 'trivia_app/puntajes.html', {'puntajes': puntajes})