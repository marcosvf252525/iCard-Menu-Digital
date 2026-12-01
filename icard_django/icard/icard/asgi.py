"""
ASGI config for icard project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

# Configura la variable de entorno 'DJANGO_SETTINGS_MODULE' para indicar la configuración del proyecto
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'icard.settings')

# Crea la aplicación ASGI usando la configuración anterior
application = get_asgi_application()
