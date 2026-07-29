from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EmpresaViewSet, RolViewSet, ClienteViewSet, UsuarioViewSet
router = DefaultRouter()
router.register(r'empresas', EmpresaViewSet, basename='empresa')
router.register(r'roles', RolViewSet, basename='rol')
router.register(r'clientes', ClienteViewSet, basename='cliente')
router.register(r'usuarios', UsuarioViewSet, basename='usuario')
urlpatterns = [path('', include(router.urls))]
    path('perfil/', views.perfil_usuario, name='perfil-usuario'),
    path('upload/', views.upload_file, name='upload-file'),
    path('upload/delete/', views.delete_file, name='delete-file'),
urlpatterns += [
]
from apps.core import views_perfil
urlpatterns += [path('perfil/', views_perfil.perfil_usuario, name='perfil-usuario')]
from django.urls import path
from . import views

urlpatterns = [
    # Rutas originales de core se mantienen aquí
]
