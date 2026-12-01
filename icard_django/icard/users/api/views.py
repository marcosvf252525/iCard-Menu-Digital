from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework.response import Response

from users.models import User
from users.api.serializers import UserSerializer


class UserApiViewSet(ModelViewSet):
    """
    CRUD de usuarios, solo para administradores.
    El cifrado de la contraseña lo hace UserSerializer al crear o editar.
    """
    permission_classes = [IsAdminUser]
    serializer_class = UserSerializer
    queryset = User.objects.all()


class UserView(APIView):
    """Devuelve los datos del usuario que inició sesión."""
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)
