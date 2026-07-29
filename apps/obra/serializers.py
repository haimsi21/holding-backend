from rest_framework import serializers
from .models import Cuadrilla, BitacoraObra, FotoAvance, ConsumoMaterial

class FotoAvanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = FotoAvance
        fields = ['id', 'bitacora', 'imagen']
        read_only_fields = ['id']

class ConsumoMaterialSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConsumoMaterial
        fields = ['id', 'bitacora', 'material', 'cantidad', 'unidad']
        read_only_fields = ['id']

class BitacoraObraSerializer(serializers.ModelSerializer):
    proyecto_nombre = serializers.CharField(source='proyecto.nombre', read_only=True)
    cuadrilla_nombre = serializers.CharField(source='cuadrilla.nombre', read_only=True, allow_null=True)
    registrado_por_nombre = serializers.CharField(source='registrado_por.get_full_name', read_only=True, allow_null=True)
    fotos = FotoAvanceSerializer(many=True, read_only=True)
    consumos = ConsumoMaterialSerializer(many=True, read_only=True)
    
    class Meta:
        model = BitacoraObra
        fields = [
            'id', 'proyecto', 'proyecto_nombre', 'fecha', 'porcentaje_avance',
            'cuadrilla', 'cuadrilla_nombre', 'registrado_por', 'registrado_por_nombre',
            'incidencias', 'fotos', 'consumos'
        ]
        read_only_fields = ['id']

class CuadrillaSerializer(serializers.ModelSerializer):
    proyecto_nombre = serializers.CharField(source='proyecto.nombre', read_only=True)
    
    class Meta:
        model = Cuadrilla
        fields = ['id', 'nombre', 'proyecto', 'proyecto_nombre']
        read_only_fields = ['id']
