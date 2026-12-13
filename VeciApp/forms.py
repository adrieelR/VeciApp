from django import forms
from .models import Cliente, Servicio
from django.core.exceptions import ValidationError

# agregar clase 

class ClienteForm(forms.ModelForm):

    largo_telefono = 9
    class Meta:
        model = Cliente
        exclude = ['usuario']

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        if nombre and any(char.isdigit() for char in nombre):
            raise ValidationError("Este campo no puede contener Numeros")

        return nombre

    def clean_telefono(self):
        telefono = self.cleaned_data.get('telefono')
        
        if telefono and len(telefono) != self.largo_telefono:
            raise ValidationError("El campo debe tener 9 digitos")

        if telefono and not all(char.isnumeric() for char in telefono):
            raise ValidationError("el campo debe contener solo números")
        return telefono

class ServicioForm(forms.ModelForm):
    descripcion_minimo = 10
    sueldo_minimo = 1000
    class Meta:
        model = Servicio
        exclude = ['cliente']

    def clean_titulo(self):
        titulo = self.cleaned_data.get('titulo')
        if titulo and any(char.isdigit() for char in titulo):
            raise ValidationError("Este campo no puede contener Numeros")
        return titulo

    def clean_descripcion(self):
        descripcion = self.cleaned_data.get('descripcion')
        if descripcion and len(descripcion) <= self.descripcion_minimo:
            raise ValidationError("El campo debe contener mas de 10 caracteres")
        return descripcion

    def clean_sueldo(self):
        sueldo = self.cleaned_data.get('sueldo')
        if sueldo < self.sueldo_minimo:
            raise ValidationError("el campo no puede ser menor a 1000")
        return sueldo

        
        
            
            
    
    
    