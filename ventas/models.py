from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
import urllib.parse

class Servicio(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    precio_costo = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nombre} ({self.usuario.username})"

class Cliente(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.nombre} ({self.usuario.username})"

class Suscripcion(models.Model):
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    servicio = models.ForeignKey(Servicio, on_delete=models.CASCADE)
    cuenta_correo = models.EmailField()
    fecha_inicio = models.DateField(default=timezone.now)
    # Pusimos un default para evitar errores de migración
    fecha_vencimiento = models.DateField(default=timezone.now)
    pagado = models.BooleanField(default=False)

    def link_whatsapp(self):
        mensaje = (
            f"Hola {self.cliente.nombre}, te saluda Cristopher de Streamzy Play. 👋\n\n"
            f"Tu servicio de *{self.servicio.nombre}* vence pronto.\n"
            f"📧 Cuenta: {self.cuenta_correo}\n"
            f"🗓 Vencimiento: {self.fecha_vencimiento}\n"
            f"💰 Monto: ${self.servicio.precio_venta}\n\n"
            f"Reporta tu pago para renovar. ¡Gracias!"
        )
        return f"https://wa.me/{self.cliente.telefono}?text={urllib.parse.quote(mensaje)}"

    def __str__(self):
        return f"{self.cliente.nombre} - {self.servicio.nombre}"