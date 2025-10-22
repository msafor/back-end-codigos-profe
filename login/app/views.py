from django.shortcuts import render, redirect
from app.forms import RegistroForm
from django.contrib.auth import login, authenticate

def iniciarSesion(request):
    if request.method == "GET":
        return render(request, "login.html")
    elif request.method == "POST":
        uname = request.POST.get("username")
        passw = request.POST.get("password")
        # Para autenticar el usuario y contraseña ingresados en el formulario HTML, NO TENEMOS que hacer
        # nosotros una consulta. Se lo delegamos al framework de django. Ellos ya tienen una función para
        # hacer la validación de autenticación.
        user = authenticate(request, username=uname, password=passw)
        # authenticate me retorna un objeto del modelo User (de django) si existe el usuario y contraseña
        # ingresados. Pero si no encuentra una coinciedencia, entonces retorna None.
        if user:
            login(request, user)
            return redirect("home")
        else:
            return render(request, "login.html", {"error": "Credenciales incorrectas"})
    

def registrar(request):
    if request.method == "GET":
        form = RegistroForm()
    elif request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            # La gracia de que usemos RegistroForm, que hereda de UserCreationForm, que a su vez está
            # enlazado con el modelo USER de djangoadmin... es que el save() se va a encargar solito de
            # encriptar la contraseña. Además, este save() retornará el objeto user recién creado.
            user = form.save()
            # login() es un método de DJANGO y se encarga de hacer login automáticamente! O sea, aquí
            # hace la consulta a la BD con las contraseñas encriptadas
            login(request, user)
            return redirect("home")

    return render(request, "registro.html", {"form": form})

def home(request):
    return render(request, "home.html")