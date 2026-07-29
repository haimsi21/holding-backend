import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser, UserManager

# ============================================================
# MANAGERS CUSTOM (Soft delete: por defecto solo trae activos)
# ============================================================
class ActivoManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(activo=True)

class TodosManager(UserManager):  # ← CAMBIO CLAVE: UserManager en lugar de Manager
    """Manager que devuelve TODO (incluyendo inactivos). Útil para admin/reportes."""
    pass

# ============================================================
# EMPRESA
# ============================================================
class Empresa(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=100, unique=True)
    razon_social = models.CharField(max_length=200, blank=True)
    rfc = models.CharField(max_length=13, blank=True, db_index=True)
    activa = models.BooleanField(default=True, db_index=True)

    objects = TodosManager()
    activos = ActivoManager()

    class Meta:
        verbose_name = "Empresa"
        verbose_name_plural = "Empresas"
        ordering = ["nombre"]

    def __str__(self):
        return self.nombre

# ============================================================
# ROL (con las 3 capas del documento conceptual)
# ============================================================
class CapaAcceso(models.TextChoices):
    OPERATIVO = "operativo", "Operativo (Captura)"
    JEFE_AREA = "jefe_area", "Jefe de Área"
    DIRECCION = "direccion", "Dirección General"

class Rol(models.Model):
    nombre = models.CharField(max_length=80, unique=True)
    descripcion = models.CharField(max_length=255, blank=True)
    capa = models.CharField(
        max_length=20, choices=CapaAcceso.choices, default=CapaAcceso.OPERATIVO,
        help_text="Capa de acceso según el documento conceptual"
    )

    class Meta:
        verbose_name = "Rol"
        verbose_name_plural = "Roles"
        ordering = ["capa", "nombre"]

    def __str__(self):
        return f"{self.nombre} ({self.get_capa_display()})"

# ============================================================
# USUARIO
# ============================================================
class Usuario(AbstractUser):
    empresas = models.ManyToManyField(Empresa, blank=True, related_name="usuarios")
    rol = models.ForeignKey(Rol, on_delete=models.SET_NULL, null=True, blank=True, related_name="usuarios")
    puesto = models.CharField(max_length=100, blank=True)

    objects = TodosManager()  # ← Ahora sí funciona porque hereda de UserManager
    activos = ActivoManager()

    class Meta:
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return self.get_full_name() or self.username

    @property
    def capa_acceso(self):
        return self.rol.capa if self.rol else None

    def es_direccion(self):
        return self.capa_acceso == CapaAcceso.DIRECCION

    def es_jefe_area_o_superior(self):
        return self.capa_acceso in (CapaAcceso.DIRECCION, CapaAcceso.JEFE_AREA)

# ============================================================
# CLIENTE
# ============================================================
class Cliente(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    razon_social = models.CharField(max_length=200, db_index=True)
    nombre_comercial = models.CharField(max_length=200, blank=True, db_index=True)
    rfc = models.CharField(max_length=13, blank=True, db_index=True)
    contacto_nombre = models.CharField(max_length=150, blank=True)
    contacto_telefono = models.CharField(max_length=20, blank=True)
    contacto_email = models.EmailField(blank=True)
    activo = models.BooleanField(default=True, db_index=True)
    empresas_relacionadas = models.ManyToManyField(Empresa, blank=True, related_name="clientes")
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    objects = TodosManager()
    activos = ActivoManager()

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ["razon_social"]
        indexes = [models.Index(fields=["activo", "razon_social"])]

    def __str__(self):
        return self.nombre_comercial or self.razon_social
