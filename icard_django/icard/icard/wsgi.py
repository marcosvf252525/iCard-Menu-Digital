"""
WSGI config for icard project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

# Configura la variable de entorno 'DJANGO_SETTINGS_MODULE' para indicar las configuraciones de Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'icard.settings')

# Crea la aplicación WSGI para que el servidor web pueda comunicarse con el proyecto Django
application = get_wsgi_application()




#Este archivo es crucial para el despliegue del proyecto en un servidor de producción, 
#como Apache o Nginx junto con Gunicorn o uWSGI, ya que facilita la conexión entre Django y el servidor web.