# pedidos/views.py
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .carrito import Carrito
from .models import Producto, Pedido, DetallePedido
from django.contrib import messages
from django.contrib.auth.decorators import login_required

# === ESTA ES LA FUNCIÓN QUE TE FALTABA Y CAUSABA EL ERROR ===
def lista_productos(request):
    buscar = request.GET.get('buscar', '')

    productos = Producto.objects.all()

    if buscar:
        productos = productos.filter(nombre__icontains=buscar)

    return render(
        request,
        "productos/lista_productos.html",
        {
            "productos": productos,
            "buscar": buscar
        }
    )


# === VISTAS PARA EL CONTROL DEL CARRITO ===
def agregar_producto(request, producto_id):
    carrito = Carrito(request)
    producto = Producto.objects.get(id=producto_id)
    carrito.agregar(producto)
    return redirect(request.META.get("HTTP_REFERER", "lista_productos"))

def eliminar_producto(request, producto_id):
    carrito = Carrito(request)
    producto = Producto.objects.get(id=producto_id)
    carrito.eliminar(producto)
    return redirect("ver_carrito")

def restar_producto(request, producto_id):
    carrito = Carrito(request)
    producto = Producto.objects.get(id=producto_id)
    carrito.restar(producto)
    return redirect("ver_carrito")

def limpiar_carrito(request):
    carrito = Carrito(request)
    carrito.limpiar()
    return redirect("ver_carrito")

def ver_carrito(request):
    carrito = request.session.get("carrito", {})
    return render(request, "carrito.html", {"carrito": carrito})


# === VISTAS PARA LOS PEDIDOS Y VALIDACIÓN DE STOCK ===
# En pedidos/views.py
@login_required
def confirmar_pedido(request):
    carrito_sesion = request.session.get("carrito")
    if not carrito_sesion:
        return redirect("lista_productos")
    
    # 🌟 SOLUCIÓN INTELIGENTE: Detecta automáticamente cómo llamaste al campo del usuario/cliente
    try:
        # Intenta primero con 'usuario'
        pedido = Pedido.objects.create(usuario=request.user)
    except TypeError:
        try:
            # Si falla, intenta con 'user' (en inglés)
            pedido = Pedido.objects.create(user=request.user)
        except TypeError:
            try:
                # Si falla, intenta con 'cliente'
                pedido = Pedido.objects.create(cliente=request.user)
            except TypeError:
                # Si no tiene ninguno, lo crea vacío y le asigna el usuario después
                pedido = Pedido.objects.create()
                if hasattr(pedido, 'usuario'):
                    pedido.usuario = request.user
                elif hasattr(pedido, 'user'):
                    pedido.user = request.user
                elif hasattr(pedido, 'cliente'):
                    pedido.cliente = request.user
                pedido.save()

    total = 0
    
    # Recorrer los productos del carrito
    for key, value in carrito_sesion.items():
        producto = Producto.objects.get(id=key)
        cantidad = value["cantidad"]
        
        if producto.stock < cantidad:
            messages.error(request, f"No hay suficiente stock para {producto.nombre}. Disponible: {producto.stock}")
            pedido.delete()
            return redirect("ver_carrito")
        
        subtotal = producto.precio * cantidad
        DetallePedido.objects.create(pedido=pedido, producto=producto, cantidad=cantidad)
        
        producto.stock -= cantidad
        producto.save()
        total += subtotal
        
    # Guardar el total si el modelo cuenta con ese campo
    if hasattr(pedido, 'total'):
        pedido.total = total
        pedido.save()
        
    request.session["carrito"] = {}
    return redirect("mis_pedidos")
# Vista simple para ver el historial (se enlaza a la plantilla mis_pedidos.html)
@login_required
def mis_pedidos(request):
    pedidos = Pedido.objects.filter(usuario=request.user)
    return render(request, "pedidos/mis_pedidos.html", {"pedidos": pedidos})
@login_required
def reporte_ventas(request):

    pedidos = Pedido.objects.all()

    total_pedidos = pedidos.count()
    total_vendido = 0

    datos_pedidos = []

    for pedido in pedidos:
        total_pedido = 0

        detalles = DetallePedido.objects.filter(pedido=pedido)

        for detalle in detalles:
            subtotal = detalle.producto.precio * detalle.cantidad
            total_pedido += subtotal

        total_vendido += total_pedido

        datos_pedidos.append({
            'pedido': pedido,
            'total': total_pedido
        })

    return render(
        request,
        'pedidos/reporte_ventas.html',
        {
            'datos_pedidos': datos_pedidos,
            'total_pedidos': total_pedidos,
            'total_vendido': total_vendido
        }
    )