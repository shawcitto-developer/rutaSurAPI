from rest_framework.routers import DefaultRouter
 
from .views import (
    ClienteViewSet,
    CategoriaServicioViewSet,
    VehiculoViewSet,
    OrdenTrabajoViewSet,
)
 
router = DefaultRouter()
router.register("clientes", ClienteViewSet)
router.register("categorias", CategoriaServicioViewSet)
router.register("vehiculos", VehiculoViewSet)
router.register("ordenes", OrdenTrabajoViewSet)
 
urlpatterns = router.urls
