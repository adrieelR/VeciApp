from django.db import models
from django.contrib.auth.models import User
CATEGORIA = [
    ('profesor','Profesor/a'),
    ('gasfiter','Gasfiter'),
    ('electricista','Electricista'),
    ('cuidados','Cuidados'),
    ('albañil','Albañil'),
    ('otros','Otros')
]

COMUNAS = [
    ('maipu','Maipú'),
    ('cerrillos','Cerrillos'),
    ('la_florida', 'La Florida'),
    ('nuñoa', 'Nuñoa'),
    ('estacion_central','Estacion Central'),
    ('peñaflor','Peñaflor'),
    ('padre_hurtado','Padre Hurtado'),
    ('renca','Renca'),
    ('talagante','Talagante'),
    ('las_condes','Las Condes')
]

ESTADO = [
    ('pendiente','PENDIENTE'),
    ('en_proceso','EN PROCESO'),
    ('finalizado','FINALIZADO')
]
# Create your models here.


#clase Cliente
class Cliente(models.Model):
    id= models.AutoField(primary_key=True, unique=True)
    usuario= models.OneToOneField(User,on_delete=models.CASCADE,related_name='cliente')
    nombre=models.CharField(max_length=50, verbose_name='nombre')
    apellido=models.CharField(max_length=50,verbose_name='apellido')
    telefono=models.CharField(max_length=20,blank=True,null=True)
    correo=models.EmailField(max_length=250, unique=True)
    calle_y_numero=models.CharField(max_length=250,verbose_name='Direccion')
    comuna=models.CharField(max_length=50, choices=COMUNAS, default='maipu')
    
    def __str__(self):
        fila = 'Nombre:' + self.nombre + ' - ' + 'correo: ' + self.correo
        return fila
   
# clase servicio
class Servicio(models.Model):
    id= models.AutoField(primary_key=True, unique=True)
    cliente=models.ForeignKey(Cliente, on_delete=models.CASCADE)
    titulo= models.CharField(max_length=100, verbose_name='titulo')
    imagen = models.ImageField(upload_to='imagenes/',verbose_name='Imagen', null=True, blank=True)
    descripcion=models.TextField(verbose_name='Descripcion',null=True)
    categoria=models.CharField(max_length=50, choices=CATEGORIA, default='profesor')
    sueldo=models.PositiveIntegerField(default=1000,verbose_name='sueldo')

    def __str__(self):
        fila = 'titulo:  ' + self.titulo + '  -  ' + 'cliente: ' + self.cliente.nombre
        return fila
    
    def delete(self, using = None, keep_parents = False):
        self.imagen.storage.delete(self.imagen.name)
        super().delete()

# clase intermediaria entre cliente-servicio
class Solicitud(models.Model):
    id=models.AutoField(primary_key=True, unique=True)
    cliente=models.ForeignKey(Cliente, on_delete=models.CASCADE)
    servicio=models.ForeignKey(Servicio, on_delete=models.CASCADE)
    fecha_solicitud=models.DateField(auto_now_add=True)
    estado=models.CharField(max_length=50,choices=ESTADO, default='pendiente')

    def __str__(self):
        fila = 'servicio_titulo:' + self.servicio.titulo + ' - ' + 'estado: ' + self.estado
        return fila
