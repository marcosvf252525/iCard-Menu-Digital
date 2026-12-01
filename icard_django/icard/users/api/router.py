from django.urls import path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView

from users.api.views import UserApiViewSet, UserView

# Se crea una instancia del enrutador por defecto de Django Rest Framework
router_user = DefaultRouter()

# Registramos el viewset 'UserApiViewSet' en el enrutador bajo el prefijo 'users'
# Esto permite manejar las operaciones CRUD de los usuarios en la API bajo la ruta '/users/'
router_user.register (
    prefix='users', basename='users', viewset=UserApiViewSet
)

# Este bloque define las rutas de la API para la autenticación y el manejo de usuarios
urlpatterns = [
    # Ruta para el login de usuarios usando JWT
    # Esta ruta devuelve un par de tokens (de acceso y de actualización) cuando el usuario se autentica correctamente
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/me/', UserView.as_view())
    # Ruta que devuelve los datos del usuario autenticado
    # 'UserView' se encarga de responder con la información del perfil del usuario que realizó la autenticación
]






# Este código permite la gestión de rutas de autenticación con JWT y operaciones CRUD para usuarios.
# 'auth/login/' permite que los usuarios obtengan un token JWT al iniciar sesión.
# 'auth/me/' devuelve los datos del usuario autenticado.
# 'users/' es manejado por el enrutador que gestiona las operaciones sobre usuarios.