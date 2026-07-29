from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CuadrillaViewSet, BitacoraObraViewSet, FotoAvanceViewSet, ConsumoMaterialViewSet
router = DefaultRouter()
router.register(r'cuadrillas', CuadrillaViewSet, basename='cuadrilla')
router.register(r'bitacoras', BitacoraObraViewSet, basename='bitacora')
router.register(r'fotos', FotoAvanceViewSet, basename='foto')
router.register(r'consumos', ConsumoMaterialViewSet, basename='consumo')
urlpatterns = [path('', include(router.urls))]
