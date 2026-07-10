from django.contrib import admin
from .models import (
    TipoHabitacion,
    Habitacion,
    Cliente,
    Reserva,
    Pago
)


@admin.register(TipoHabitacion)
class TipoHabitacionAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "descripcion")
    search_fields = ("nombre",)


@admin.register(Habitacion)
class HabitacionAdmin(admin.ModelAdmin):
    list_display = (
        "numero",
        "tipo",
        "precio",
        "disponible"
    )

    list_filter = (
        "tipo",
        "disponible",
    )

    search_fields = (
        "numero",
    )


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = (
        "nombres",
        "apellidos",
        "dni",
        "telefono",
        "correo",
    )

    search_fields = (
        "nombres",
        "apellidos",
        "dni",
    )


@admin.register(Reserva)
class ReservaAdmin(admin.ModelAdmin):
    list_display = (
        "cliente",
        "habitacion",
        "fecha_ingreso",
        "fecha_salida",
        "estado",
        "total",
    )

    list_filter = (
        "estado",
    )


@admin.register(Pago)
class PagoAdmin(admin.ModelAdmin):
    list_display = (
        "reserva",
        "fecha_pago",
        "monto",
        "metodo",
    )