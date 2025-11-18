from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import render
from django_filters import rest_framework as filters
from datetime import datetime

# Importaciones de los modelos
from transporte.models import Vehiculo, Aeronave, Conductor, Piloto, Ruta, Despacho, Cliente, Carga
from transporte.serializers import VehiculoSerializer, AeronaveSerializer, ConductorSerializer, PilotoSerializer, RutaSerializer, DespachoSerializer, ClienteSerializer, CargaSerializer

# Importar permisos
from .permissions import IsAdminOrReadOnly

# Filtros personalizados
class VehiculoFilter(filters.FilterSet):
    tipo_transporte = filters.CharFilter(field_name='tipo_transporte', lookup_expr='icontains')

    class Meta:
        model = Vehiculo
        fields = ['tipo_transporte']


class ConductorFilter(filters.FilterSet):
    nombre = filters.CharFilter(field_name='nombre', lookup_expr='icontains')

    class Meta:
        model = Conductor
        fields = ['nombre']


class ClienteFilter(filters.FilterSet):
    nombre = filters.CharFilter(field_name='nombre', lookup_expr='icontains')

    class Meta:
        model = Cliente
        fields = ['nombre']


class RutaFilter(filters.FilterSet):
    origen = filters.CharFilter(field_name='origen', lookup_expr='icontains')
    destino = filters.CharFilter(field_name='destino', lookup_expr='icontains')

    class Meta:
        model = Ruta
        fields = ['origen', 'destino']


# Crear las vistas con autenticación JWT y permisos

class VehiculoViewSet(viewsets.ModelViewSet):
    queryset = Vehiculo.objects.all()
    serializer_class = VehiculoSerializer
    permission_classes = [IsAuthenticated]  # Requiere autenticación JWT
    filterset_class = VehiculoFilter  # Filtro para tipo de transporte


class AeronaveViewSet(viewsets.ModelViewSet):
    queryset = Aeronave.objects.all()
    serializer_class = AeronaveSerializer
    permission_classes = [IsAuthenticated]  # Requiere autenticación JWT


class ConductorViewSet(viewsets.ModelViewSet):
    queryset = Conductor.objects.all()
    serializer_class = ConductorSerializer
    permission_classes = [IsAdminOrReadOnly]  # Requiere autenticación JWT y solo personal autorizado para gestionar
    filterset_class = ConductorFilter  # Filtro por nombre del conductor


class PilotoViewSet(viewsets.ModelViewSet):
    queryset = Piloto.objects.all()
    serializer_class = PilotoSerializer
    permission_classes = [IsAdminOrReadOnly]  # Requiere autenticación JWT y solo personal autorizado para gestionar


class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.all()
    serializer_class = RutaSerializer
    permission_classes = [IsAuthenticated]  # Requiere autenticación JWT
    filterset_class = RutaFilter  # Filtro por origen y destino


class DespachoViewSet(viewsets.ModelViewSet):
    queryset = Despacho.objects.all()
    serializer_class = DespachoSerializer
    permission_classes = [IsAuthenticated]  # Requiere autenticación JWT


class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [IsAuthenticated]  # Requiere autenticación JWT
    filterset_class = ClienteFilter  # Filtro por nombre del cliente


class CargaViewSet(viewsets.ModelViewSet):
    queryset = Carga.objects.all()
    serializer_class = CargaSerializer
    permission_classes = [IsAuthenticated]  # Requiere autenticación JWT


# Vista de la página de inicio
def home(request):
    # Pasa el año actual al template
    current_year = datetime.now().year
    return render(request, 'transporte/index.html', {'year': current_year})
