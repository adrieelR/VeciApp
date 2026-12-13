from django.shortcuts import render, redirect
from .models import Servicio, Cliente, Solicitud
from .forms import ServicioForm, ClienteForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
# Create your views here.

def registro(request):
    if request.method == 'POST':
        form_usuario= UserCreationForm(request.POST)
        cliente = ClienteForm(request.POST)

        if form_usuario.is_valid() and cliente.is_valid():
            usuario = form_usuario.save()

            cliente = cliente.save(commit=False)
            cliente.usuario = usuario
            cliente.save()
            return redirect('login')

    else:
        form_usuario = UserCreationForm()
        cliente = ClienteForm()

    return render(request,'registro.html',{'user_form': form_usuario,'cliente_form': cliente })

"""


def detalle(request, id):
    servicio = Servicio.objects.get(id=id)
    return render(request,'servicios/detalle.html',{'servicio':servicio})


"""
@login_required
def solicitud(request,id):
    servicio = Servicio.objects.get(id=id)
    filtro = Solicitud.objects.filter(cliente=request.user.cliente,servicio=servicio)
    if servicio.cliente != request.user.cliente and not filtro:
        solicitud = Solicitud(cliente=request.user.cliente,servicio=servicio)
        solicitud.save()

    return redirect('mis_solicitudes')

@login_required
def mis_solicitudes(request):
    solicitudes = Solicitud.objects.filter(cliente=request.user.cliente)
    return render(request,'mis_solicitudes.html',{'solicitudes': solicitudes})


def inicio(request):
    servicio = Servicio.objects.all()
    return render(request,'paginas/inicio.html',{'servicio':servicio})

def nosotros(request):
    return render(request,'paginas/nosotros.html')

def servicios(request):
    servicio = Servicio.objects.all()
    return render(request,'servicios/index.html',{'servicio':servicio})

@login_required
def crear(request):
    formulario = ServicioForm(request.POST or None, request.FILES or None)
    if formulario.is_valid():
        servicio = formulario.save(commit=False)
        servicio.cliente = request.user.cliente
        servicio.save()
        return redirect('servicios')
    return render(request,'servicios/crear.html',{'formulario': formulario})

@login_required
def editar(request, id):
    servicio = Servicio.objects.get(id=id)
    if servicio.cliente == request.user.cliente:
        formulario = ServicioForm(request.POST or None, request.FILES or None, instance=servicio)
        if formulario.is_valid() and request.POST:
            formulario.save()
            return redirect('servicios')
    else:
        return redirect('servicios')
    
    return render(request,'servicios/editar.html',{'formulario':formulario})

def detalle(request, id):
    servicio = Servicio.objects.get(id=id)
    return render(request,'servicios/detalle.html',{'servicio':servicio})

@login_required
def eliminar(request,id):
    servicio = Servicio.objects.get(id=id)
    if servicio.cliente == request.user.cliente:
        servicio.delete()
    return redirect('servicios')

