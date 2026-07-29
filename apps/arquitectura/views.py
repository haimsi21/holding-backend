from rest_framework import viewsets, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import PropuestaDiseno, ArchivoDiseno
from .serializers import PropuestaDisenoSerializer, PropuestaDisenoListSerializer, ArchivoDisenoSerializer

class PropuestaDisenoViewSet(viewsets.ModelViewSet):
    serializer_class = PropuestaDisenoSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['cliente', 'proyecto', 'estatus', 'arquitecto_responsable']
    search_fields = ['cliente__razon_social', 'proyecto__nombre', 'version']
    ordering = ['-creado_en']
    
    def get_queryset(self):
        return PropuestaDiseno.objects.select_related(
            'cliente', 'proyecto', 'arquitecto_responsable'
        ).prefetch_related('archivos').all()
    
    def get_serializer_class(self):
        if self.action == 'list':
            return PropuestaDisenoListSerializer
        return PropuestaDisenoSerializer

class ArchivoDisenoViewSet(viewsets.ModelViewSet):
    queryset = ArchivoDiseno.objects.select_related('propuesta').all()
    serializer_class = ArchivoDisenoSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['propuesta', 'tipo']
    ordering = ['-subido_en']
