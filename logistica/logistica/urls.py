from django.contrib import admin
from django.urls import path, include 
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('admin/', admin.site.urls),  # Ruta para el panel de administración
    path('', views.home, name='home'),                   # Página de inicio (opcional)
    path('api/', include('transporte.urls')),  # Rutas de la API
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # Rutas para generar la documentación Swagger/OpenAPI
    path('schema/', SpectacularAPIView.as_view(), name='schema'),  # Ruta para el esquema OpenAPI
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),  # Ruta para Swagger UI
]
