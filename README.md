# 🍔 iCard — Menú digital y pedidos para restaurantes

Aplicación web para restaurantes: el cliente **escanea el código QR de su mesa**, ve la carta, hace su pedido y pide la cuenta desde el celular. El personal gestiona mesas, pedidos y cobros desde un panel de administración.

Proyecto académico (2024), desarrollado a partir del curso **iCard de TinCode** y mejorado después con correcciones de seguridad y pruebas automatizadas.

## Funcionalidades

**Cliente (sin registrarse)**
- Entra a la carta de su mesa con un código QR.
- Navega por categorías y productos.
- Arma un carrito y envía su pedido a cocina.
- Ve el estado de sus pedidos y pide la cuenta (efectivo o tarjeta).

**Personal del restaurante (con inicio de sesión)**
- Panel con el estado de todas las mesas y alertas de pedidos pendientes.
- Marca pedidos como entregados, cobra y cierra la cuenta de cada mesa.
- Administra usuarios, categorías, productos (con imagen) y mesas.
- Historial de pagos.
- Genera el código QR de cada mesa.

## Tecnologías

| Capa | Herramientas |
|---|---|
| Backend | Python, Django 5, Django REST Framework, JWT (SimpleJWT), django-filter, django-cors-headers |
| Documentación de la API | Swagger y ReDoc (drf-yasg) |
| Base de datos | SQLite |
| Frontend | React 18, React Router, Semantic UI React, Formik + Yup, Sass, qrcode.react |

## Arquitectura

```
icard_react  (React, puerto 3000) ──HTTP/JSON──► icard_django  (API REST, puerto 8000) ──► SQLite
```

El backend se divide en apps de Django: `users`, `categories`, `products`, `tables`, `orders` y `payments`. Cada una expone su API en `api/`.

## Seguridad

- **Inicio de sesión con JWT.** El token dura 1 día; si vence, el frontend cierra la sesión.
- **Permisos por rol:**
  - El cliente sin sesión solo puede ver la carta, hacer pedidos pendientes y pedir la cuenta.
  - Marcar entregado, cerrar pedidos y cobrar requiere sesión del personal.
  - Gestionar usuarios es solo para administradores.
- **Contraseñas:**
  - Se guardan cifradas con el hash de Django y se validan con las reglas de seguridad de Django.
  - La API nunca las devuelve, ni siquiera cifradas.
- **CORS restringido** al frontend (no a cualquier dominio).
- **Configuración sensible por variables de entorno:**
  - `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS` y `CORS_ALLOWED_ORIGINS`.
  - En producción, la app no arranca sin una `SECRET_KEY` propia.

## Pruebas

14 pruebas automatizadas del backend sobre:
- Los permisos de cliente y personal.
- El manejo de contraseñas.

```bash
cd icard_django/icard
python manage.py test
```

## Cómo ejecutarlo

**Backend** (Python 3.10–3.12):
```bash
cd icard_django
python -m venv envs/icard
envs\icard\Scripts\activate          # En Linux/Mac: source envs/icard/bin/activate
pip install -r requirements.txt
cd icard
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
La API queda en `http://127.0.0.1:8000`. La documentación está en `/docs/` (Swagger) y `/redocs/` (ReDoc).

**Frontend** (Node.js 18 o superior):
```bash
cd icard_react
yarn install        # o: npm install
yarn start          # o: npm start
```
Abre `http://localhost:3000`.
- Panel de administración: `/admin`.
- Carta de una mesa: `/client/<número de mesa>`.

## Autor

**Marcos Villafuerte Fajardo** — [GitHub @marcosvf252525](https://github.com/marcosvf252525)
