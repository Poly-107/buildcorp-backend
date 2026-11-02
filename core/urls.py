from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    HerramientaViewSet,
    ContratistaViewSet,
    PrestamoViewSet,
    MantenimientoViewSet
)

router = DefaultRouter()
router.register(r'herramientas', HerramientaViewSet)
router.register(r'contratistas', ContratistaViewSet)
router.register(r'prestamos', PrestamoViewSet)
router.register(r'mantenimientos', MantenimientoViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]