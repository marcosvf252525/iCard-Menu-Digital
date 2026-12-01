from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from icard.permissions import PaymentPermission
from payments.models import Payment
from payments.api.serializers import PaymentSerializer


class PaymentApiViewSet(ModelViewSet):
    permission_classes = [PaymentPermission]
    serializer_class = PaymentSerializer
    queryset = Payment.objects.all()
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['table', 'statusPayment']
    ordering_fields = '__all__'