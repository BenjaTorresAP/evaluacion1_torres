from django.contrib import admin
from .models import Procedimiento

@admin.register(Procedimiento)
class ProcedimientoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'verificar', 'reparar')
    search_fields = ('nombre',)