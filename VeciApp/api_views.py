from django.shortcuts import render
from .serializers import ServicioSerializer, SolicitudSerializer
from .models import Servicio, Solicitud
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView
from django.http import Http404
from rest_framework.permissions import IsAuthenticatedOrReadOnly, IsAuthenticated


class ServicioList(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly] # se agrega esta linea para que no se puedan hacer operaciones sin el token
    def get(self, request):
        servicio = Servicio.objects.all()
        serializer = ServicioSerializer(servicio, many = True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ServicioSerializer(data = request.data)
        if serializer.is_valid():
            serializer.save(cliente=request.user.cliente)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ServicioDetail(APIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    def get_object(self, pk):
        try:
            return Servicio.objects.get(pk=pk)
        except Servicio.DoesNotExist:
            raise Http404

    def get(self, request, pk):
        servicio = self.get_object(pk)
        serializer = ServicioSerializer(servicio)
        return Response(serializer.data)

    def put(self, request, pk):
        servicio = self.get_object(pk)
        if servicio.cliente != request.user.cliente:
            return Response(status=status.HTTP_403_FORBIDDEN)
        serializer = ServicioSerializer(servicio, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        servicio = self.get_object(pk)
        if servicio.cliente != request.user.cliente:
            return Response(status=status.HTTP_403_FORBIDDEN)
        servicio.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class SolicitudList(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        solicitud = Solicitud.objects.filter(cliente = request.user.cliente)
        serializer = SolicitudSerializer(solicitud, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = SolicitudSerializer(data= request.data)
        if serializer.is_valid():
            servicio = serializer.validated_data['servicio']
            if servicio.cliente == request.user.cliente:
                return Response({"detail": "No puedes postular a tu propio servicio"}, status=status.HTTP_400_BAD_REQUEST)
            if Solicitud.objects.filter(cliente=request.user.cliente, servicio=servicio).exists():
                return Response({"detail": "Ya postulaste a es te servicio"}, status=status.HTTP_400_BAD_REQUEST)
            serializer.save(cliente=request.user.cliente)
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

