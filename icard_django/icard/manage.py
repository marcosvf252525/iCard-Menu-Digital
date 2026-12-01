#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    # Configura el entorno de Django indicando el archivo de configuración a utilizar
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'icard.settings')
    try:
        # Importa y ejecuta la función para correr comandos desde la línea de comandos de Django
        from django.core.management import execute_from_command_line
    except ImportError as exc:
         # Si hay un error de importación, lo muestra y sugiere verificar la instalación de Django
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # Ejecuta el comando pasado por la línea de comandos
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()  # Llama a la función principal cuando el archivo se ejecuta directamente
