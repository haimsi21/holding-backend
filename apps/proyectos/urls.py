from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProyectoViewSet, FaseViewSet
router = DefaultRouter()
router.register(r'proyectos', ProyectoViewSet, basename='proyecto')
router.register(r'fases', FaseViewSet, basename='fase')
urlpatterns = [path('', include(router.urls))]
