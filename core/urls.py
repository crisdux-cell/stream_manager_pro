from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
from ventas.views import dashboard, tienda_vendedor

urlpatterns = [
    path('admin/', admin.site.urls),
    path('dashboard/', dashboard, name='dashboard'),
    path('tienda/<str:username>/', tienda_vendedor, name='tienda'),
    
    # Esto soluciona tu error 404: 
    # Manda la página principal a TU tienda personal automáticamente
    path('', RedirectView.as_view(url='/tienda/admin/')), 
]