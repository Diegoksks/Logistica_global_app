# permissions.py
from rest_framework import permissions

class IsAdminOrReadOnly(permissions.BasePermission):
    """
    Permiso personalizado que permite a los administradores gestionar los recursos de conductores y pilotos.
    Los usuarios no administradores solo pueden ver los datos.
    """
    def has_permission(self, request, view):
        # Permitir solo a los administradores gestionar los recursos
        if request.method in permissions.SAFE_METHODS:
            return True
        # Si el usuario es administrador
        return request.user.is_staff
