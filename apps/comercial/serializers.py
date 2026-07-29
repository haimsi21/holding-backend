from rest_framework import serializers
from .models import Lead, Cotizacion, Contrato

class LeadSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source='cliente.razon_social', read_only=True)
    empresa_nombre = serializers.CharField(source='empresa.nombre', read_only=True)
    responsable_nombre = serializers.CharField(source='responsable.get_full_name', read_only=True)
    
    class Meta:
        model = Lead
        fields = ['id', 'cliente', 'cliente_nombre', 'empresa', 'empresa_nombre', 'origen', 'estatus', 'responsable', 'responsable_nombre', 'notas', 'creado_en']
        read_only_fields = ['id', 'creado_en']

class CotizacionSerializer(serializers.ModelSerializer):
    lead_cliente = serializers.CharField(source='lead.cliente.razon_social', read_only=True)
    
    class Meta:
        model = Cotizacion
        fields = ['id', 'lead', 'lead_cliente', 'concepto', 'monto', 'vigencia', 'aprobada', 'creado_en']
        read_only_fields = ['id', 'creado_en']

class ContratoSerializer(serializers.ModelSerializer):
    cliente = serializers.CharField(source='cotizacion.lead.cliente.razon_social', read_only=True)
    monto = serializers.DecimalField(source='cotizacion.monto', max_digits=14, decimal_places=2, read_only=True)
    
    class Meta:
        model = Contrato
        fields = ['id', 'cotizacion', 'cliente', 'monto', 'fecha_firma']
        read_only_fields = ['id', 'cliente', 'monto']
