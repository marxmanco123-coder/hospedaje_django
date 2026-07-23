from django.urls import path
from . import views

urlpatterns = [

    path("", views.root_redirect, name="root_redirect"),

    path("inicio/", views.inicio, name="inicio"),

    path(
        "habitaciones/",
        views.lista_habitaciones,
        name="lista_habitaciones"
    ),

    path(
        "reservar/<int:id>/",
        views.reservar_habitacion,
        name="reservar_habitacion"
    ),

    path(
        "mis-reservas/",
        views.mis_reservas,
        name="mis_reservas"
    ),

    path(
        "historial/",
        views.historial_reservas,
        name="historial_reservas"
    ),

    path(
        "reporte/",
        views.reporte_reservas,
        name="reporte_reservas"
    ),
]