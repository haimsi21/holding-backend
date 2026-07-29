from rest_framework import viewsets, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Factura, FacturaDetalle, CuentaPorCobrar
from .serializers import FacturaSerializer, FacturaDetalleSerializer, CuentaPorCobrarSerializer

class FacturaViewSet(viewsets.ModelViewSet):
    serializer_class = FacturaSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['cliente', 'pagada']
    search_fields = ['cliente__razon_social', 'folio_fiscal']
    ordering = ['-fecha']
    
    def get_queryset(self):
        return Factura.objects.select_related(
            'cliente'
        ).prefetch_related('detalles__empresa').all()

class FacturaDetalleViewSet(viewsets.ModelViewSet):
    queryset = FacturaDetalle.objects.select_related('factura', 'empresa').all()
    serializer_class = FacturaDetalleSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['factura', 'empresa', 'modulo_origen']
    ordering = ['-id']

class CuentaPorCobrarViewSet(viewsets.ModelViewSet):
    serializer_class = CuentaPorCobrarSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['factura']
    ordering = ['fecha_vencimiento']
    
    def get_queryset(self):
        return CuentaPorCobrar.objects.select_related(
            'factura__cliente'
        ).all()
