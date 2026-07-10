from django.db import migrations


def create_initial_habitaciones(apps, schema_editor):
    TipoHabitacion = apps.get_model('hospedaje', 'TipoHabitacion')
    Habitacion = apps.get_model('hospedaje', 'Habitacion')

    if not TipoHabitacion.objects.exists():
        tipo_simple = TipoHabitacion.objects.create(
            nombre='Simple',
            descripcion='Habitación individual básica'
        )
        tipo_doble = TipoHabitacion.objects.create(
            nombre='Doble',
            descripcion='Habitación con dos camas'
        )
        tipo_suite = TipoHabitacion.objects.create(
            nombre='Suite',
            descripcion='Suite con sala y vista privilegiada'
        )
    else:
        tipo_simple = TipoHabitacion.objects.filter(nombre='Simple').first()
        tipo_doble = TipoHabitacion.objects.filter(nombre='Doble').first()
        tipo_suite = TipoHabitacion.objects.filter(nombre='Suite').first()

    if not Habitacion.objects.exists():
        Habitacion.objects.create(
            numero='101',
            tipo=tipo_simple,
            precio='120.00',
            disponible=True,
            descripcion='Habitación económica con vista al jardín.'
        )
        Habitacion.objects.create(
            numero='102',
            tipo=tipo_doble,
            precio='180.00',
            disponible=True,
            descripcion='Habitación familiar con balcones amplios.'
        )
        Habitacion.objects.create(
            numero='201',
            tipo=tipo_suite,
            precio='260.00',
            disponible=True,
            descripcion='Suite premium con vista panorámica y sala separada.'
        )


def remove_initial_habitaciones(apps, schema_editor):
    TipoHabitacion = apps.get_model('hospedaje', 'TipoHabitacion')
    Habitacion = apps.get_model('hospedaje', 'Habitacion')

    Habitacion.objects.filter(numero__in=['101', '102', '201']).delete()
    TipoHabitacion.objects.filter(nombre__in=['Simple', 'Doble', 'Suite']).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('hospedaje', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(create_initial_habitaciones, remove_initial_habitaciones),
    ]
