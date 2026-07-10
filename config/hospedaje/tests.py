from django.test import TestCase
from .models import TipoHabitacion, Habitacion, Cliente, Reserva


class TipoHabitacionTest(TestCase):

    def test_crear_tipo(self):
        tipo = TipoHabitacion.objects.create(
            nombre="Simple",
            descripcion="Habitación simple"
        )

        self.assertEqual(tipo.nombre, "Simple")


class HabitacionTest(TestCase):

    def setUp(self):
        self.tipo = TipoHabitacion.objects.create(
            nombre="Simple",
            descripcion="Habitación simple"
        )

    def test_crear_habitacion(self):
        habitacion = Habitacion.objects.create(
            numero="101",
            tipo=self.tipo,
            precio=120.00,
            disponible=True,
            descripcion="Vista al jardín"
        )

        self.assertEqual(habitacion.numero, "101")
        self.assertTrue(habitacion.disponible)


class ReservaTest(TestCase):

    def setUp(self):

        self.tipo = TipoHabitacion.objects.create(
            nombre="Doble",
            descripcion="Habitación doble"
        )

        self.habitacion = Habitacion.objects.create(
            numero="201",
            tipo=self.tipo,
            precio=180.00,
            disponible=True,
            descripcion="Vista al mar"
        )

        self.cliente = Cliente.objects.create(
            nombres="Angel",
            apellidos="Manco",
            dni="12345678",
            telefono="987654321",
            correo="angel@gmail.com"
        )

    def test_crear_reserva(self):

        reserva = Reserva.objects.create(
            cliente=self.cliente,
            habitacion=self.habitacion,
            fecha_ingreso="2026-07-20",
            fecha_salida="2026-07-22",
            estado="Pendiente",
            total=360.00
        )

        self.assertEqual(reserva.cliente.nombres, "Angel")
        self.assertEqual(reserva.habitacion.numero, "201")
        self.assertEqual(reserva.estado, "Pendiente")