from django.contrib import admin
from django.urls import path
from app import views as v

urlpatterns = [
    path('admin/', admin.site.urls),
    path("login/", v.iniciarSesion),
    path("register/", v.registrar, name="registrar"),
    path("", v.home, name="home"),
]
