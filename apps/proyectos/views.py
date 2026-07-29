from rest_framework import viewsets, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Proyecto, Fase
from .serializers import ProyectoSerializer, ProyectoListSerializer, FaseSerializer

class ProyectoViewSet(viewsets.ModelViewSet):
    serializer_class = ProyectoSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['empresa', 'cliente', 'activo', 'responsable']
    search_fields = ['nombre', 'cliente__razon_social']
    ordering = ['-creado_en']
    
    def get_queryset(self):
        # select_related para FKs, prefetch_related para relaciones inversas (fases)
        return Proyecto.objects.select_related('cliente', 'empresa', 'responsable', 'contrato').prefetch_related('fases').all()
    
    def get_serializer_class(self):
        if self.action == 'list':
            return ProyectoListSerializer
        return ProyectoSerializer

class FaseViewSet(viewsets.ModelViewSet):
    queryset = Fase.objects.select_related('proyecto').all()
    serializer_class = FaseSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['proyecto', 'completada']
    ordering = ['fecha_compromiso']
