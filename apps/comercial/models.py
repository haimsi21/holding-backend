import uuid
from django.db import models
from apps.core.models import Empresa, Cliente, Usuario

class Lead(models.Model):
    ESTATUS = [("nuevo", "Nuevo"), ("en_seguimiento", "En seguimiento"), ("ganado", "Ganado"), ("perdido", "Perdido")]
    ORIGEN = [("referido", "Referido"), ("web", "Sitio web"), ("redes", "Redes sociales"), ("otro", "Otro")]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name="leads")
    empresa = models.ForeignKey(Empresa, on_delete=models.PROTECT, related_name="leads")
    origen = models.CharField(max_length=20, choices=ORIGEN, default="otro")
    estatus = models.CharField(max_length=20, choices=ESTATUS, default="nuevo", db_index=True)
    responsable = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, related_name="leads")
    notas = models.TextField(blank=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]
        indexes = [models.Index(fields=["estatus", "empresa"])]

    def __str__(self):
        return f"{self.cliente} — {self.empresa}"

class Cotizacion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    lead = models.ForeignKey(Lead, on_delete=models.CASCADE, related_name="cotizaciones")
    concepto = models.CharField(max_length=255)
    monto = models.DecimalField(max_digits=14, decimal_places=2)
    vigencia = models.DateField()
    archivo = models.FileField(upload_to="cotizaciones/", blank=True, null=True)
    aprobada = models.BooleanField(default=False, db_index=True)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Cotización {self.concepto} — {self.lead.cliente}"

class Contrato(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    cotizacion = models.OneToOneField(Cotizacion, on_delete=models.CASCADE, related_name="contrato")
    fecha_firma = models.DateField()
    archivo = models.FileField(upload_to="contratos/", blank=True, null=True)

    def __str__(self):
        return f"Contrato {self.id} — {self.cotizacion.lead.cliente}"
