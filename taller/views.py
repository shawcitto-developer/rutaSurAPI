from django.db.models import ProtectedError
from rest_framework import viewsets
from rest_framework.permissions import BasePermission
from rest_framework.response import Response
 
from .models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
from .serializers import (
    ClienteSerializer,
    CategoriaServicioSerializer,
    VehiculoSerializer,
    OrdenTrabajoSerializer,
)
 
 
class PermisoPorRol(BasePermission):
    # Solo permite consultar, crear o editar a usuarios conectados.
    # Solo un administrador puede eliminar registros.
 
    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        if request.method == "DELETE":
            return request.user.is_staff
        return True
 
 
class BaseViewSet(viewsets.ModelViewSet):
    # ModelViewSet permite listar, crear, ver, editar y eliminar.
    permission_classes = [PermisoPorRol]
 
    def destroy(self, request, *args, **kwargs):
        # Si el registro está usado por otro, no se elimina y muestra un error.
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "No se puede eliminar: tiene registros relacionados."},
                status=400,
            )
 
 
class ClienteViewSet(BaseViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
 
 
class CategoriaServicioViewSet(BaseViewSet):
    queryset = CategoriaServicio.objects.all()
    serializer_class = CategoriaServicioSerializer
 
    def get_queryset(self):
        # Permite buscar categorías activas o inactivas con ?activa=true o ?activa=false.
        qs = super().get_queryset()
        activa = self.request.query_params.get("activa")
        if activa is not None:
            qs = qs.filter(activa=activa.lower() in ("true", "1", "si", "sí"))
        return qs
 
 
class VehiculoViewSet(BaseViewSet):
    queryset = Vehiculo.objects.select_related("propietario")
    serializer_class = VehiculoSerializer
 
 
class OrdenTrabajoViewSet(BaseViewSet):
    queryset = OrdenTrabajo.objects.select_related("vehiculo", "categoria")
    serializer_class = OrdenTrabajoSerializer
