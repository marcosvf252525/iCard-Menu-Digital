from django.contrib.auth.password_validation import validate_password as validar_password
from rest_framework import serializers

from users.models import User


class UserSerializer(serializers.ModelSerializer):
    """
    Serializa usuarios para la API.

    La contraseña solo se recibe (write_only): nunca se devuelve en las respuestas,
    ni siquiera cifrada. Se guarda siempre con set_password (hash de Django).
    """

    password = serializers.CharField(
        write_only=True, required=False, allow_blank=True, style={'input_type': 'password'}
    )

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'password', 'is_active', 'is_staff']

    def validate_password(self, value):
        # Aplica los validadores de contraseña de settings (longitud mínima, contraseñas comunes, etc.)
        if value:
            validar_password(value)
        return value

    def create(self, validated_data):
        password = validated_data.pop('password', '')
        if not password:
            raise serializers.ValidationError({'password': 'La contraseña es obligatoria.'})
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

    def update(self, instance, validated_data):
        # Si la contraseña viene vacía, se conserva la actual del usuario editado
        password = validated_data.pop('password', '')
        for campo, valor in validated_data.items():
            setattr(instance, campo, valor)
        if password:
            instance.set_password(password)
        instance.save()
        return instance
