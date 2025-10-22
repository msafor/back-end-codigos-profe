from django.contrib import admin
from django.urls import path
from app import views as v

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", v.index),
    path("tipo-producto/s", v.tipoProducto, name="tipo-productos"),
    path("crear_tipo_producto/", v.crearTipoProducto, name="crear_tipo_producto"),
    path("productos/", v.productos, name="productos"),
    path("crear_producto/", v.crearProducto, name="crear_producto"),
    path("actualizar_producto/<int:id>", v.actualizarProducto, name="actualizar_producto"),
    path("eliminar_producto/<int:id>", v.eliminarProducto, name="eliminar_producto"),
]
