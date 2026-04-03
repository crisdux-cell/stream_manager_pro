from django.shortcuts import render, get_object_or_404
from django.db.models import Sum
from django.utils import timezone
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Servicio, Suscripcion

def tienda_vendedor(request, username):
    # Buscamos al vendedor por su nombre de usuario
    vendedor = get_object_or_404(User, username=username)
    # Solo mostramos los servicios que ese vendedor cargó
    servicios = Servicio.objects.filter(usuario=vendedor)
    return render(request, 'ventas/home.html', {'servicios': servicios, 'vendedor': vendedor})

@login_required
def dashboard(request):
    hoy = timezone.now().date()
    
    # Filtramos para que el que entró vea solo lo suyo
    mis_suscripciones = Suscripcion.objects.filter(usuario=request.user)
    
    ventas_pagadas = mis_suscripciones.filter(pagado=True)
    total_ventas = ventas_pagadas.aggregate(total=Sum('servicio__precio_venta'))['total'] or 0
    total_costos = ventas_pagadas.aggregate(total=Sum('servicio__precio_costo'))['total'] or 0
    ganancia_neta = total_ventas - total_costos

    pendientes = mis_suscripciones.filter(fecha_vencimiento__lte=hoy, pagado=False)

    context = {
        'total_ventas': total_ventas,
        'ganancia_neta': ganancia_neta,
        'pendientes': pendientes,
        'hoy': hoy
    }
    return render(request, 'ventas/dashboard.html', context)