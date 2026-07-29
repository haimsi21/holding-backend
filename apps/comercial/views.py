from rest_framework import viewsets, permissions
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import Lead, Cotizacion, Contrato
from .serializers import LeadSerializer, CotizacionSerializer, ContratoSerializer

class LeadViewSet(viewsets.ModelViewSet):
    queryset = Lead.objects.select_related('cliente', 'empresa', 'responsable').all()
    serializer_class = LeadSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['empresa', 'estatus', 'origen']
    search_fields = ['cliente__razon_social', 'notas']
    ordering = ['-creado_en']

class CotizacionViewSet(viewsets.ModelViewSet):
    queryset = Cotizacion.objects.select_related('lead__cliente').all()
    serializer_class = CotizacionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['lead', 'aprobada']
    ordering = ['-creado_en']

class ContratoViewSet(viewsets.ModelViewSet):
    queryset = Contrato.objects.select_related('cotizacion__lead__cliente').all()
    serializer_class = ContratoSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['cotizacion']
    ordering = ['-fecha_firma']
