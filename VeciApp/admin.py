from django.contrib import admin
from .models import Servicio,Cliente,Solicitud
# Register your models here.


@admin.register(Cliente)
class AdminCliente(admin.ModelAdmin):
    list_display = ('nombre','apellido','comuna','correo',)
    list_filter = ('comuna',)
    search_fields= ('nombre','apellido','correo',)
    

@admin.register(Servicio)
class AdminServicio(admin.ModelAdmin):
    list_display = ('titulo','cliente','categoria','sueldo')
    search_fields= ('titulo',)
    list_filter = ('categoria',)

@admin.register(Solicitud)
class AdminSolicitud(admin.ModelAdmin):
    list_display = ('id','cliente','servicio','fecha_solicitud','estado')
    list_display_links = ('id',)
    list_editable = ('estado',)
    list_filter = ('estado',)
