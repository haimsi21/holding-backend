from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_resumen(request):
    return Response({
        'proyectos_activos': 0,
        'avance_promedio': 0,
        'cxc_pendiente': 0.0,
        'alertas': 0,
        'detalle_alertas': {'proyectos_retrasados': 0, 'leads_nuevos_sin_atender': 0}
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_graficas(request):
    return Response({
        'ventas_por_empresa': [],
        'facturacion_mensual': [],
        'avance_proyectos': [],
        'empleados_por_empresa': [],
        'pedidos_por_estatus': [],
        'proyectos_por_empresa': [],
        'bitacoras_por_proyecto': []
    })
