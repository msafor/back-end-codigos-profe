from django.shortcuts import redirect, render

from app.forms import ProyectoForm
from app.models import Proyecto

def inicio(request):
    return render(request, "index.html")

def listaProyectos(request):
    proyectos = Proyecto.objects.all()
    return render(request, "proyectos/index.html", {"proyectos": proyectos})

def crearProyecto(request):
    form = ProyectoForm()
    if request.method == "POST":
        # Te acuerdas que aquí teníamos que ir atributo por atributo obteniendo la info que venía en request.POST ??
        # Ahora nos ahorramos todo eso con simplemente poner el request.POST como parámetro de ProyectoForm()
        form = ProyectoForm(request.POST)
        # is_valid() es una función que ejecuta todas las validaciones que tiene el Form que tú diseñaste.
        # Si pasa todas las validaciones, retorna True y podemos guardar con seguridad en la BD
        if form.is_valid():
            form.save()
            return redirect("listaProyectos")

    return render(request, "proyectos/form.html", {"form": form, "tipo": "Crear"})

def actualizarProyecto(request, id):
    proyecto = Proyecto.objects.get(id = id)
    if request.method == "GET":
        # En este caso, estamos creando un objeto de ProyectoForm inmediatamente con los datos que vienen del modelo.
        # Por eso le pasamos como parámetro en "instance" el objeto proyecto que tiene la fila de la BD.
        form = ProyectoForm(instance=proyecto)
        return render(request, "proyectos/form.html", {"form": form, "tipo": "Actualizar"})
    elif request.method == "POST":
        form = ProyectoForm(request.POST, instance=proyecto)
        if form.is_valid():
            form.save()
        
        return redirect("listaProyectos")
    
    # Esta línea es por seguridad, por si viniera una solicitud con un VERB que no sea GET ni POST.
    return redirect("listaProyectos")