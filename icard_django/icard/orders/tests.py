from rest_framework.test import APITestCase

from orders.models import Order
from payments.models import Payment
from tables.models import Table
from users.models import User


class OrderPaymentPermissionTests(APITestCase):
    """El cliente (sin sesión) solo puede pedir y pedir la cuenta; el resto es del personal."""

    def setUp(self):
        self.mesa = Table.objects.create(number=1)
        self.pedido = Order.objects.create(table=self.mesa, status='PENDING')
        self.mesero = User.objects.create_user(
            username='mesero', email='mesero@example.com', password='ClaveMesero#2024', is_staff=True
        )

    # ---- Cliente sin sesión ----
    def test_cliente_ve_los_pedidos_de_su_mesa(self):
        respuesta = self.client.get(f'/api/orders/?table={self.mesa.id}')
        self.assertEqual(respuesta.status_code, 200)

    def test_cliente_hace_un_pedido_pendiente(self):
        respuesta = self.client.post('/api/orders/', {'table': self.mesa.id, 'status': 'PENDING'}, format='json')
        self.assertEqual(respuesta.status_code, 201)

    def test_cliente_no_crea_pedidos_ya_entregados(self):
        respuesta = self.client.post('/api/orders/', {'table': self.mesa.id, 'status': 'DELIVERED'}, format='json')
        self.assertEqual(respuesta.status_code, 401)

    def test_cliente_pide_la_cuenta(self):
        pago = self.client.post('/api/payments/', {
            'table': self.mesa.id, 'totalPayment': '25.50', 'paymentType': 'CASH', 'statusPayment': 'PENDING',
        }, format='json')
        self.assertEqual(pago.status_code, 201)
        respuesta = self.client.patch(f'/api/orders/{self.pedido.id}/', {'payment': pago.json()['id']}, format='json')
        self.assertEqual(respuesta.status_code, 200)

    def test_cliente_no_marca_entregado_ni_cierra_ni_borra(self):
        self.assertEqual(self.client.patch(f'/api/orders/{self.pedido.id}/', {'status': 'DELIVERED'}, format='json').status_code, 401)
        self.assertEqual(self.client.patch(f'/api/orders/{self.pedido.id}/', {'close': True}, format='json').status_code, 401)
        self.assertEqual(self.client.delete(f'/api/orders/{self.pedido.id}/').status_code, 401)
        self.assertTrue(Order.objects.filter(id=self.pedido.id, status='PENDING', close=False).exists())

    def test_cliente_no_puede_marcar_un_pago_como_pagado(self):
        pago = Payment.objects.create(table=self.mesa, totalPayment=10, paymentType='CARD', statusPayment='PENDING')
        self.assertEqual(self.client.patch(f'/api/payments/{pago.id}/', {'statusPayment': 'PAID'}, format='json').status_code, 401)
        self.assertEqual(self.client.post('/api/payments/', {
            'table': self.mesa.id, 'totalPayment': '5.00', 'paymentType': 'CASH', 'statusPayment': 'PAID',
        }, format='json').status_code, 401)

    # ---- Personal con sesión ----
    def test_personal_marca_entregado_y_cierra(self):
        self.client.force_authenticate(self.mesero)
        self.assertEqual(self.client.patch(f'/api/orders/{self.pedido.id}/', {'status': 'DELIVERED'}, format='json').status_code, 200)
        self.assertEqual(self.client.patch(f'/api/orders/{self.pedido.id}/', {'close': True}, format='json').status_code, 200)
        self.pedido.refresh_from_db()
        self.assertEqual(self.pedido.status, 'DELIVERED')
        self.assertTrue(self.pedido.close)

    def test_personal_cobra_un_pago(self):
        pago = Payment.objects.create(table=self.mesa, totalPayment=10, paymentType='CARD', statusPayment='PENDING')
        self.client.force_authenticate(self.mesero)
        self.assertEqual(self.client.patch(f'/api/payments/{pago.id}/', {'statusPayment': 'PAID'}, format='json').status_code, 200)
