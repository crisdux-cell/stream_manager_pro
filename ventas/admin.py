from django.contrib import admin
from .models import Servicio, Cliente, Suscripcion

class BaseInquilinoAdmin(admin.ModelAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(usuario=request.user)

    def save_model(self, request, obj, form, change):
        if not change:
            obj.usuario = request.user
        super().save_model(request, obj, form, change)

    def get_exclude(self, request, obj=None):
        if request.user.is_superuser:
            return []
        return ['usuario']

@admin.register(Servicio)
class ServicioAdmin(BaseInquilinoAdmin):
    list_display = ('nombre', 'precio_venta', 'usuario')

@admin.register(Cliente)
class ClienteAdmin(BaseInquilinoAdmin):
    list_display = ('nombre', 'telefono', 'usuario')

@admin.register(Suscripcion)
class SuscripcionAdmin(BaseInquilinoAdmin):
    list_display = ('cliente', 'servicio', 'fecha_vencimiento', 'pagado')
    list_filter = ('pagado', 'fecha_vencimiento')
    list_editable = ('pagado',)