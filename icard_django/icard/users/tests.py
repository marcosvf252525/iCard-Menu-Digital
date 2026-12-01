from rest_framework.test import APITestCase

from users.models import User


class UserApiTests(APITestCase):
    def setUp(self):
        self.admin = User.objects.create_superuser(
            username='admin', email='admin@example.com', password='ClaveAdmin#2024'
        )
        self.mesero = User.objects.create_user(
            username='mesero', email='mesero@example.com', password='ClaveMesero#2024', is_staff=True
        )
        self.client.force_authenticate(self.admin)

    def test_la_contrasena_nunca_se_devuelve(self):
        respuesta = self.client.get('/api/users/')
        self.assertEqual(respuesta.status_code, 200)
        for usuario in respuesta.json():
            self.assertNotIn('password', usuario)

    def test_crear_usuario_guarda_la_contrasena_cifrada(self):
        respuesta = self.client.post('/api/users/', {
            'username': 'nuevo', 'email': 'nuevo@example.com', 'password': 'OtraClave#2024',
        }, format='json')
        self.assertEqual(respuesta.status_code, 201)
        nuevo = User.objects.get(email='nuevo@example.com')
        self.assertNotEqual(nuevo.password, 'OtraClave#2024')
        self.assertTrue(nuevo.check_password('OtraClave#2024'))

    def test_crear_usuario_sin_contrasena_falla(self):
        respuesta = self.client.post('/api/users/', {
            'username': 'sinclave', 'email': 'sinclave@example.com', 'password': '',
        }, format='json')
        self.assertEqual(respuesta.status_code, 400)

    def test_editar_sin_contrasena_conserva_la_del_usuario_editado(self):
        # Antes, editar a otro usuario sin escribir contraseña le asignaba la del administrador
        respuesta = self.client.patch(f'/api/users/{self.mesero.id}/', {
            'first_name': 'Juan', 'password': '',
        }, format='json')
        self.assertEqual(respuesta.status_code, 200)
        self.mesero.refresh_from_db()
        self.assertEqual(self.mesero.first_name, 'Juan')
        self.assertTrue(self.mesero.check_password('ClaveMesero#2024'))
        self.assertFalse(self.mesero.check_password('ClaveAdmin#2024'))

    def test_editar_con_contrasena_la_cambia(self):
        respuesta = self.client.patch(f'/api/users/{self.mesero.id}/', {
            'password': 'NuevaClave#2024',
        }, format='json')
        self.assertEqual(respuesta.status_code, 200)
        self.mesero.refresh_from_db()
        self.assertTrue(self.mesero.check_password('NuevaClave#2024'))

    def test_solo_administradores_gestionan_usuarios(self):
        self.mesero.is_staff = False
        self.mesero.save()
        self.client.force_authenticate(self.mesero)
        self.assertEqual(self.client.get('/api/users/').status_code, 403)
        self.client.force_authenticate(None)
        self.assertEqual(self.client.get('/api/users/').status_code, 401)
