from rest_framework import viewsets, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Cuadrilla, BitacoraObra, FotoAvance, ConsumoMaterial
from .serializers import CuadrillaSerializer, BitacoraObraSerializer, FotoAvanceSerializer, ConsumoMaterialSerializer

class CuadrillaViewSet(viewsets.ModelViewSet):
    queryset = Cuadrilla.objects.select_related('proyecto').all()
    serializer_class = CuadrillaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['proyecto']
    ordering = ['nombre']

class BitacoraObraViewSet(viewsets.ModelViewSet):
    serializer_class = BitacoraObraSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['proyecto', 'cuadrilla', 'fecha']
    search_fields = ['proyecto__nombre', 'incidencias']
    ordering = ['-fecha']
    
    def get_queryset(self):
        return BitacoraObra.objects.select_related(
            'proyecto', 'cuadrilla', 'registrado_por'
        ).prefetch_related('fotos', 'consumos').all()

class FotoAvanceViewSet(viewsets.ModelViewSet):
    queryset = FotoAvance.objects.select_related('bitacora').all()
    serializer_class = FotoAvanceSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['bitacora']
    ordering = ['-id']

class ConsumoMaterialViewSet(viewsets.ModelViewSet):
    queryset = ConsumoMaterial.objects.select_related('bitacora').all()
    serializer_class = ConsumoMaterialSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['bitacora']
    ordering = ['-id']
