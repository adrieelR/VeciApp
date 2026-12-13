from django.urls import path
from . import views
from django.conf import settings
from django.contrib.staticfiles.urls import static


#url

urlpatterns = [
    path("", views.inicio,name='inicio'),
    path('registro/',views.registro,name='registro'),
    path("nosotros", views.nosotros,name='nosotros'),
    path('servicios', views.servicios,name='servicios'),
    path('mis_solicitudes/',views.mis_solicitudes,name='mis_solicitudes'),
    path('servicios/crear',views.crear, name='crear'),
    path('servicios/editar',views.editar,name='editar'),
    path('servicios/detalle/<int:id>',views.detalle,name='detalle'),
    path('servicios/solicitud/<int:id>',views.solicitud,name='solicitud'),
    path('eliminar<int:id>',views.eliminar,name='eliminar'),
    path('servicios/editar/<int:id>',views.editar, name='editar'),
    

]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)    