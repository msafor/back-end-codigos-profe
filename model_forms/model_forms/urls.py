from django.contrib import admin
from django.urls import path
from app import views as v

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", v.inicio),
    path("proyectos/", v.listaProyectos, name="listaProyectos"),
    path("proyectos/crear/", v.crearProyecto, name="crearProyecto"),
    path("proyectos/actualizar/<int:id>|", v.actualizarProyecto, name="actualizarProyecto"),
]
