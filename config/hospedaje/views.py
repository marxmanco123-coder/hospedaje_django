from datetime import date

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect, get_object_or_404

from .models import Habitacion, Reserva, Cliente


class CustomLoginView(LoginView):
    template_name = "hospedaje/registration/login.html"
    redirect_authenticated_user = True

    def form_valid(self, form):
        remember = self.request.POST.get("remember")
        if not remember:
            self.request.session.set_expiry(0)
        return super().form_valid(form)



# ==========================
# ROOT / LOGIN REDIRECT
# ==========================

def root_redirect(request):

    if request.user.is_authenticated:
        return redirect("inicio")

    return redirect("login")


# ==========================
# INICIO
# ==========================

@login_required(login_url="/login/")
def inicio(request):

    return render(
        request,
        "hospedaje/inicio.html"
    )



# ==========================
# HABITACIONES
# ==========================

@login_required(login_url="/login/")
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



# ==========================
# RESERVAR HABITACIÓN
# ==========================

@login_required(login_url="/login/")
def reservar_habitacion(request, id):


    habitacion = get_object_or_404(
        Habitacion,
        id=id
    )


    form_data = {

        "nombres":"",
        "apellidos":"",
        "dni":"",
        "telefono":"",
        "correo":"",
        "fecha_ingreso":"",
        "fecha_salida":"",

    }



    if request.method == "POST":


        form_data = {

            "nombres": request.POST.get("nombres",""),
            "apellidos": request.POST.get("apellidos",""),
            "dni": request.POST.get("dni",""),
            "telefono": request.POST.get("telefono",""),
            "correo": request.POST.get("correo",""),
            "fecha_ingreso": request.POST.get("fecha_ingreso",""),
            "fecha_salida": request.POST.get("fecha_salida",""),

        }



        if not habitacion.disponible:

            messages.error(
                request,
                "Habitación no disponible"
            )



        elif not all(form_data.values()):

            messages.error(
                request,
                "Complete todos los campos"
            )



        else:


            fecha_ingreso = date.fromisoformat(
                form_data["fecha_ingreso"]
            )

            fecha_salida = date.fromisoformat(
                form_data["fecha_salida"]
            )


            dias = (
                fecha_salida - fecha_ingreso
            ).days



            if dias <= 0:

                messages.error(
                    request,
                    "Fecha incorrecta"
                )


            else:


                cliente, creado = Cliente.objects.get_or_create(

                    dni=form_data["dni"],

                    defaults={

                        "nombres":form_data["nombres"],
                        "apellidos":form_data["apellidos"],
                        "telefono":form_data["telefono"],
                        "correo":form_data["correo"],

                    }

                )


                total = habitacion.precio * dias



                Reserva.objects.create(

                    cliente=cliente,

                    habitacion=habitacion,

                    fecha_ingreso=fecha_ingreso,

                    fecha_salida=fecha_salida,

                    estado="Pendiente",

                    total=total

                )



                habitacion.disponible=False

                habitacion.save()



                messages.success(
                    request,
                    "Reserva creada correctamente"
                )


                return redirect(
                    "mis_reservas"
                )



    return render(

        request,

        "hospedaje/reservar.html",

        {

            "habitacion":habitacion,

            "form_data":form_data

        }

    )



# ==========================
# RESERVAS
# ==========================


@login_required(login_url="/login/")
def mis_reservas(request):

    reservas = Reserva.objects.all()


    return render(

        request,

        "hospedaje/mis_reservas.html",

        {

            "reservas":reservas

        }

    )



@login_required(login_url="/login/")
def historial_reservas(request):

    reservas = Reserva.objects.all()


    return render(

        request,

        "hospedaje/historial_reservas.html",

        {

            "reservas":reservas

        }

    )


@login_required(login_url="/login/")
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
