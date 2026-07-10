from django import forms
from .models import Habitacion, Cliente, Reserva


class HabitacionForm(forms.ModelForm):

    class Meta:
        model = Habitacion
        fields = "__all__"


class ClienteForm(forms.ModelForm):

    class Meta:
        model = Cliente
        fields = "__all__"


class ReservaForm(forms.ModelForm):

    class Meta:
        model = Reserva
        fields = "__all__"

        widgets = {
            "fecha_ingreso": forms.DateInput(attrs={"type": "date"}),
            "fecha_salida": forms.DateInput(attrs={"type": "date"}),
        }