from django.db import models


class TipoHabitacion(models.Model):
    nombre = models.CharField(max_length=50)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return self.nombre


class Habitacion(models.Model):
    numero = models.CharField(max_length=10, unique=True)
    tipo = models.ForeignKey(TipoHabitacion, on_delete=models.CASCADE)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    disponible = models.BooleanField(default=True)
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return f"Habitación {self.numero}"


class Cliente(models.Model):
    nombres = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    dni = models.CharField(max_length=8, unique=True)
    telefono = models.CharField(max_length=15)
    correo = models.EmailField()

    def __str__(self):
        return f"{self.nombres} {self.apellidos}"


class Reserva(models.Model):

    ESTADOS = [
        ("Pendiente", "Pendiente"),
        ("Confirmada", "Confirmada"),
        ("Cancelada", "Cancelada"),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    habitacion = models.ForeignKey(Habitacion, on_delete=models.CASCADE)

    fecha_ingreso = models.DateField()
    fecha_salida = models.DateField()

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS,
        default="Pendiente"
    )

    total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Reserva #{self.id}"


class Pago(models.Model):

    METODOS = [
        ("Efectivo", "Efectivo"),
        ("Tarjeta", "Tarjeta"),
        ("Yape", "Yape"),
        ("Plin", "Plin"),
    ]

    reserva = models.ForeignKey(Reserva, on_delete=models.CASCADE)

    fecha_pago = models.DateField(auto_now_add=True)

    monto = models.DecimalField(max_digits=10, decimal_places=2)

    metodo = models.CharField(
        max_length=20,
        choices=METODOS
    )

    def __str__(self):
        return f"Pago #{self.id}"