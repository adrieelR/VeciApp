from rest_framework import serializers
from VeciApp.models import Servicio, Cliente,Solicitud

#clase servicio Serializer
class ServicioSerializer(serializers.ModelSerializer):
    descripcion_minimo = 10
    sueldo_minimo = 1000
    class Meta:
        model = Servicio
        fields = ['id','cliente','titulo','imagen','descripcion','categoria','sueldo']
        read_only_fields = ['id', 'cliente']


    def validate_titulo(self, value):
        if value and any(char.isdigit() for char in value):
            raise serializers.ValidationError("El titulo no puede contener numeros")
        return value

    def validate_descripcion(self, value):
        if value and len(value.strip()) <= self.descripcion_minimo:
            raise serializers.ValidationError(f"el campo debe contener mas de {self.descripcion_minimo} caracteres")
        return value

    def validate_sueldo(self, value):
        if value is not None and value < self.sueldo_minimo:
            raise serializers.ValidationError(f"el campo no puede ser menor a {self.sueldo_minimo}")
        return value


class SolicitudSerializer(serializers.ModelSerializer):
    class Meta:
        model = Solicitud
        fields = ['id','cliente','servicio','fecha_solicitud', 'estado']
        read_only_fields = ['id','cliente', 'fecha_solicitud', 'estado']