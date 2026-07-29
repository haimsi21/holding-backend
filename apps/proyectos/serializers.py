from rest_framework import serializers
from .models import Proyecto, Fase

class FaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fase
        fields = ['id', 'nombre', 'porcentaje_avance', 'fecha_compromiso', 'completada']
        read_only_fields = ['id']

class ProyectoSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source='cliente.razon_social', read_only=True)
    empresa_nombre = serializers.CharField(source='empresa.nombre', read_only=True)
    responsable_nombre = serializers.CharField(source='responsable.get_full_name', read_only=True)
    fases = FaseSerializer(many=True, read_only=True)
    avance_promedio = serializers.ReadOnlyField()
    
    class Meta:
        model = Proyecto
        fields = ['id', 'nombre', 'cliente', 'cliente_nombre', 'empresa', 'empresa_nombre', 'contrato', 'presupuesto_total', 'fecha_inicio', 'fecha_fin_estimada', 'responsable', 'responsable_nombre', 'activo', 'avance_promedio', 'fases', 'creado_en']
        read_only_fields = ['id', 'creado_en', 'avance_promedio']

class ProyectoListSerializer(serializers.ModelSerializer):
    cliente_nombre = serializers.CharField(source='cliente.razon_social', read_only=True)
    empresa_nombre = serializers.CharField(source='empresa.nombre', read_only=True)
    
    class Meta:
        model = Proyecto
        fields = ['id', 'nombre', 'cliente_nombre', 'empresa_nombre', 'presupuesto_total', 'fecha_inicio', 'activo', 'avance_promedio']
