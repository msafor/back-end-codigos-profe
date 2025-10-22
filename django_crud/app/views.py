from django.shortcuts import render, redirect
from django.contrib import messages
from app.models import Producto, TipoProducto

def index(request):
    return render(request, "index.html")

def tipoProducto(request):
    listaTipoProducto = TipoProducto.objects.all()
    data = {"listaTP": listaTipoProducto}
    return render(request, "tipo_producto/tabla.html", data)

def crearTipoProducto(request):

    if request.method == "GET":
        return render(request, "tipo_producto/crear.html")
    elif request.method == "POST":
        # Para recuperar la información que viene desde HTML (siempre que hayas seguido los 3 pasos),
        # vamos a hacerlo a través del objeto request. Como la información viene viajando por POST, entonces
        # haremos request.POST. Esto te retorna TODOS LOS DATOS en formato DICTIONARY.
        # Para obtener un valor específico, usaremos el método .get que tienen los diccionarios y apuntaremos
        # como clave al valor que le hayas puesto en el NAME del elemento HTML.
        nombre = request.POST.get("nombre")
        # Creamos un nuevo objeto de TipoProducto para insertarlo en la BD
        nuevoTipoProducto = TipoProducto()
        nuevoTipoProducto.nombre = nombre
        # Para hacer un insert invocamos al método save() a partir del objeto que es un modelo de la BD
        nuevoTipoProducto.save()
        # Ahora redireccionamos a la tabla de Tipos de Producto
        return redirect("tipo-productos")

def productos(request):
    productos = Producto.objects.all()
    return render(request, "producto/tabla.html", {"productos": productos})

def crearProducto(request):
    if request.method == "GET":
        listaTipoProductos = TipoProducto.objects.all()
        return render(request, "producto/crear.html", {"listaTP": listaTipoProductos})
    elif request.method == "POST":
        nombre = request.POST.get("nombre")
        stock = request.POST.get("stock")
        precio = request.POST.get("precio")
        tipoProductoId = request.POST.get("tipoProductoId")

        p = Producto()
        p.nombre = nombre
        p.stock = stock
        p.precio = precio
        # En vista de que el atributo tipoProducto NO ES UN ENTERO, aquí NO LE PODEMOS PASAR el tipoProductoID
        # que viene desde HTML. Lo que espera que le pasemos es un OBJETO de la clase TipoProducto.

        # Entonces, qué tenemos que hacer??
        # Con el ID seleccionado por el usuario vamos a buscar ese TipoProducto a la base de datos.
        # SELECT * FROM tipo_producto WHERE id = :tipoProductoId
        objetoTipoProducto = TipoProducto.objects.get(id=tipoProductoId)
        # Ahora ya tenemos el objeto de TipoProducto correcto para asociarlo a p.tipoProducto
        p.tipoProducto = objetoTipoProducto

        p.save()
        return redirect("productos") 

def actualizarProducto(request, id):
    if request.method == "GET":
        try:
            # Para actualizar un producto, ANTES DE MOSTRAR EL FORMULARIO tenemos que obtener los datos de ese
            # producto en la BD y traspasarlo al formulario actualizar.html
            producto = Producto.objects.get(id=id)
            listaTipoProductos = TipoProducto.objects.all()
        except Producto.DoesNotExist:
            return redirect("productos")
        except:
            return redirect("productos")
        
        return render(request, "producto/actualizar.html", 
                    {"producto": producto, "listaTP": listaTipoProductos})
    elif request.method == "POST":
        try:
            p = Producto()
            p.id = request.POST.get("id")
            p.nombre = request.POST.get("nombre")
            p.stock = request.POST.get("stock")
            p.precio = request.POST.get("precio")

            tipoProductoId = request.POST.get("tipoProductoId")
            objetoTipoProducto = TipoProducto.objects.get(id=tipoProductoId)
            # Ahora ya tenemos el objeto de TipoProducto correcto para asociarlo a p.tipoProducto
            p.tipoProducto = objetoTipoProducto

            # IMPORTANTE!! El método save() sirve tanto para insertar como para actualizar.
            # Cómo sabe Django si tiene que insertar o actualizar??
            # SIMPLE! Si viene ID y existe el campo en la BD, actualizar.
            # Si NO viene ID, quiere decir que es un registro nuevo, por lo tanto inserta.
            p.save()
        except TipoProducto.DoesNotExist():
            # Para enviar mensajes de error de DJANGO, tendremos que hacer este import:
            # from django.contrib import messages
            # OJO!! No vayas a confundir con otros import de messages. Tiene que ser el de django.
            messages.error(request, "No existe el tipo de producto seleccionado")
            print("ERROR al encontrar el tipo de producto seleccionado")
        except:
            messages.error(request, "No existe el tipo de producto seleccionado")
        finally:
            # finally es un bloque del try que SIEMPRE se va a ejecutar, sea que se caiga o no el código.
            return redirect("productos")

def eliminarProducto(request, id):
    try:
        if request.method == "POST":
            # Para eliminar una fila de la base de datos (recuerda que estamos trabajando con objeto), tenemos que
            # primeramente buscar esa fila y tenerla aquí como un OBJETO. Por eso lo vamos a buscar con .get()
            producto = Producto.objects.get(id=id)
            # Ahora que ya tenemos el objeto en nuestro poder, invocamos a través del objeto a delete()
            producto.delete()
            messages.success(request, "Producto eliminado correctamente")
    except Producto.DoesNotExist:
        messages.error(request, "Producto no encontrado")
    except:
        messages.error(request, "No se pudo eliminar el producto")
    finally:
        return redirect("productos")