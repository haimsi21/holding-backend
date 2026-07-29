import uuid
from django.db import models
from apps.core.models import Usuario
from apps.proyectos.models import Proyecto


class Cuadrilla(models.Model):
    nombre = models.CharField(max_length=100)
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name="cuadrillas")

    def __str__(self):
        return self.nombre


class BitacoraObra(models.Model):
    """Obra siempre nace de un Proyecto — FK obligatoria."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name="bitacoras")
    fecha = models.DateField()
    porcentaje_avance = models.PositiveSmallIntegerField()
    cuadrilla = models.ForeignKey(Cuadrilla, on_delete=models.SET_NULL, null=True, related_name="bitacoras")
    registrado_por = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, related_name="bitacoras")
    incidencias = models.TextField(blank=True)

    class Meta:
        ordering = ["-fecha"]
        verbose_name = "Bitácora de obra"
        verbose_name_plural = "Bitácoras de obra"

    def __str__(self):
        return f"{self.proyecto.nombre} — {self.fecha}"


class FotoAvance(models.Model):
    bitacora = models.ForeignKey(BitacoraObra, on_delete=models.CASCADE, related_name="fotos")
    imagen = models.ImageField(upload_to="obra/avances/%Y/%m/")

    def __str__(self):
        return f"Foto — {self.bitacora}"


class ConsumoMaterial(models.Model):
    """Consumo de materiales en obra (referencia a inventario, futuro módulo/integración)."""
    bitacora = models.ForeignKey(BitacoraObra, on_delete=models.CASCADE, related_name="consumos")
    material = models.CharField(max_length=150)
    cantidad = models.DecimalField(max_digits=10, decimal_places=2)
    unidad = models.CharField(max_length=20, default="pza")

    def __str__(self):
        return f"{self.material} ({self.cantidad} {self.unidad})"
