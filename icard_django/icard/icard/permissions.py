"""
Permisos de la API.

En iCard el cliente pide desde su mesa (escaneando un QR) sin iniciar sesión.
Estos permisos le dejan hacer solo lo necesario; todo lo demás requiere que el
personal del restaurante haya iniciado sesión.
"""
from rest_framework.permissions import BasePermission, SAFE_METHODS


class OrderPermission(BasePermission):
    """
    Cliente sin sesión: puede ver pedidos, hacer un pedido nuevo (pendiente)
    y pedir la cuenta (asignar un pago a su pedido).
    Marcar como entregado, cerrar o borrar pedidos requiere iniciar sesión.
    """

    def has_permission(self, request, view):
        if request.user and request.user.is_authenticated:
            return True
        if request.method in SAFE_METHODS:
            return True
        if request.method == 'POST':
            return request.data.get('status', 'PENDING') == 'PENDING' and not request.data.get('close')
        if request.method == 'PATCH':
            return set(request.data.keys()) == {'payment'}
        return False


class PaymentPermission(BasePermission):
    """
    Cliente sin sesión: puede ver pagos y pedir la cuenta (crear un pago pendiente).
    Cobrar (marcar como pagado), editar o borrar pagos requiere iniciar sesión.
    """

    def has_permission(self, request, view):
        if request.user and request.user.is_authenticated:
            return True
        if request.method in SAFE_METHODS:
            return True
        if request.method == 'POST':
            return request.data.get('statusPayment') == 'PENDING'
        return False
