from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import FacturaViewSet, FacturaDetalleViewSet, CuentaPorCobrarViewSet
router = DefaultRouter()
router.register(r'facturas', FacturaViewSet, basename='factura')
router.register(r'detalles', FacturaDetalleViewSet, basename='detalle')
router.register(r'cxc', CuentaPorCobrarViewSet, basename='cxc')
urlpatterns = [path('', include(router.urls))]
