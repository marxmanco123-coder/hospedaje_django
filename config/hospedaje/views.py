from datetime import date

from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404

from .models import Habitacion, Reserva, Cliente


def inicio(request):
    return render(request, "hospedaje/inicio.html")


def lista_habitaciones(request):
    buscar = request.GET.get("buscar", "")

    habitaciones = Habitacion.objects.all()

    if buscar:
        habitaciones = habitaciones.filter(
            tipo__nombre__icontains=buscar
        )

    return render(
        request,
        "hospedaje/lista_habitaciones.html",
        {
            "habitaciones": habitaciones,
            "buscar": buscar
        }
    )


def reservar_habitacion(request, id):

    habitacion = get_object_or_404(Habitacion, id=id)
    form_data = {
        "nombres": "",
        "apellidos": "",
        "dni": "",
        "telefono": "",
        "correo": "",
        "fecha_ingreso": "",
        "fecha_salida": "",
    }

    if request.method == "POST":
        form_data = {
            "nombres": request.POST.get("nombres", "").strip(),
            "apellidos": request.POST.get("apellidos", "").strip(),
            "dni": request.POST.get("dni", "").strip(),
            "telefono": request.POST.get("telefono", "").strip(),
            "correo": request.POST.get("correo", "").strip(),
            "fecha_ingreso": request.POST.get("fecha_ingreso", ""),
            "fecha_salida": request.POST.get("fecha_salida", ""),
        }

        if not habitacion.disponible:
            messages.error(request, "Esta habitación ya no está disponible.")
        elif not all(form_data.values()):
            messages.error(request, "Completa todos los datos del cliente y las fechas.")
        else:
            try:
                fecha_ingreso = date.fromisoformat(form_data["fecha_ingreso"])
                fecha_salida = date.fromisoformat(form_data["fecha_salida"])
                if fecha_salida <= fecha_ingreso:
                    raise ValueError("La fecha de salida debe ser posterior a la de ingreso.")
            except ValueError:
                messages.error(request, "Las fechas no son válidas. Usa el formato AAAA-MM-DD y selecciona una salida posterior al ingreso.")
            else:
                dias = (fecha_salida - fecha_ingreso).days
                if dias <= 0:
                    messages.error(request, "La fecha de salida debe ser después de la fecha de ingreso.")
                else:
                    cliente, created = Cliente.objects.get_or_create(
                        dni=form_data["dni"],
                        defaults={
                            "nombres": form_data["nombres"],
                            "apellidos": form_data["apellidos"],
                            "telefono": form_data["telefono"],
                            "correo": form_data["correo"],
                        },
                    )

                    if not created:
                        cliente.nombres = form_data["nombres"]
                        cliente.apellidos = form_data["apellidos"]
                        cliente.telefono = form_data["telefono"]
                        cliente.correo = form_data["correo"]
                        cliente.save()

                    total = habitacion.precio * dias
                    Reserva.objects.create(
                        cliente=cliente,
                        habitacion=habitacion,
                        fecha_ingreso=fecha_ingreso,
                        fecha_salida=fecha_salida,
                        estado="Pendiente",
                        total=total,
                    )

                    habitacion.disponible = False
                    habitacion.save()

                    messages.success(request, "Reserva confirmada con éxito.")
                    return redirect("mis_reservas")

    return render(
        request,
        "hospedaje/reservar.html",
        {
            "habitacion": habitacion,
            "form_data": form_data,
        }
    )


def mis_reservas(request):

    reservas = Reserva.objects.all()

    return render(
        request,
        "hospedaje/mis_reservas.html",
        {
            "reservas": reservas
        }
    )


def historial_reservas(request):

    reservas = Reserva.objects.all()

    return render(
        request,
        "hospedaje/historial_reservas.html",
        {
            "reservas": reservas
        }
    )


def reporte_reservas(request):

    reservas = Reserva.objects.all()

    total = reservas.count()

    return render(
        request,
        "hospedaje/reporte_reservas.html",
        {
            "reservas": reservas,
            "total": total
        }
    )