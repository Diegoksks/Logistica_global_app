from django.urls import path, include
from rest_framework.routers import DefaultRouter
from logistica.views import VehiculoViewSet, AeronaveViewSet, ConductorViewSet, PilotoViewSet, RutaViewSet, DespachoViewSet, ClienteViewSet, CargaViewSet  # Cambiar importación relativa a absoluta

# Crear el enrutador
router = DefaultRouter()
router.register(r'vehiculos', VehiculoViewSet)
router.register(r'aeronaves', AeronaveViewSet)
router.register(r'conductores', ConductorViewSet)
router.register(r'pilotos', PilotoViewSet)
router.register(r'rutas', RutaViewSet)
router.register(r'despachos', DespachoViewSet)
router.register(r'clientes', ClienteViewSet)
router.register(r'cargas', CargaViewSet)

# Definir las rutas
urlpatterns = router.urls
