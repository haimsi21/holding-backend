import uuid
from django.db import models
from apps.core.models import Empresa, Cliente, Usuario
from apps.comercial.models import Contrato


class Proyecto(models.Model):
    """Hub central: casi todo cuelga de aquí."""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=200, db_index=True)
    cliente = models.ForeignKey(Cliente, on_delete=models.PROTECT, related_name="proyectos")
    empresa = models.ForeignKey(Empresa, on_delete=models.PROTECT, related_name="proyectos")
    contrato = models.ForeignKey(
        Contrato, on_delete=models.SET_NULL, null=True, blank=True, related_name="proyectos"
    )
    presupuesto_total = models.DecimalField(max_digits=14, decimal_places=2)
    fecha_inicio = models.DateField()
    fecha_fin_estimada = models.DateField()
    responsable = models.ForeignKey(
        Usuario, on_delete=models.SET_NULL, null=True, related_name="proyectos_a_cargo"
    )
    activo = models.BooleanField(default=True, db_index=True)  # ← índice
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-creado_en"]
        indexes = [
            models.Index(fields=["activo", "empresa"]),
            models.Index(fields=["activo", "fecha_inicio"]),
        ]

    def __str__(self):
        return self.nombre

    @property
    def avance_promedio(self):
        """Calcula el % de avance ponderado de las fases."""
        fases = self.fases.all()
        if not fases.exists():
            return 0
        return sum(f.porcentaje_avance for f in fases) / fases.count()


class Fase(models.Model):
    """Hitos del proyecto."""
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name="fases")
    nombre = models.CharField(max_length=150)
    porcentaje_avance = models.PositiveSmallIntegerField(default=0)
    fecha_compromiso = models.DateField()
    completada = models.BooleanField(default=False, db_index=True)  # ← índice

    class Meta:
        ordering = ["fecha_compromiso"]

    def __str__(self):
        return f"{self.proyecto.nombre} — {self.nombre}"
