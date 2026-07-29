from django.contrib import admin
from .models import Proyecto, Fase


class FaseInline(admin.TabularInline):
    model = Fase
    extra = 1


@admin.register(Proyecto)
class ProyectoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "cliente", "empresa", "presupuesto_total", "fecha_inicio", "activo")
    list_filter = ("empresa", "activo")
    search_fields = ("nombre",)
    inlines = [FaseInline]
