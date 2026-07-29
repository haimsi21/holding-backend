from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Empresa, Rol, Cliente

User = get_user_model()

class EmpresaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Empresa
        fields = ['id', 'nombre', 'razon_social', 'rfc', 'activa']

class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = ['id', 'nombre', 'descripcion', 'capa']

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = ['id', 'razon_social', 'nombre_comercial', 'rfc', 'contacto_nombre', 'contacto_telefono', 'contacto_email', 'creado_en']
        read_only_fields = ['id', 'creado_en']

class UsuarioSerializer(serializers.ModelSerializer):
    nombre_completo = serializers.ReadOnlyField()
    capa_acceso = serializers.ReadOnlyField()
    
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'nombre_completo', 'rol', 'puesto', 'capa_acceso', 'is_active']
        read_only_fields = ['id', 'nombre_completo', 'capa_acceso']
