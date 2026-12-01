"""
URL configuration for icard project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from users.api.router import router_user
from categories.api.router import router_category
from products.api.router import router_product
from tables.api.router import router_table
from orders.api.router import router_orders
from payments.api.router import router_payments

# Configura el esquema de la documentación Swagger
schema_view = get_schema_view(
   openapi.Info(
      title="iCard - ApiDoc",  # Título de la documentación
      default_version='v1',  # Versión de la API
      description="Documentación de la api  de iCard", # Descripción
      license=openapi.License(name="BSD License"), # Licencia
   ),
   public=True,
)

# Define las rutas principales de la aplicación
urlpatterns = [
    path('admin/', admin.site.urls), # Ruta para la interfaz de administración
    path('docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'), # Ruta para la interfaz Swagger de la API
    path('redocs/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'), # Ruta para la interfaz Redoc de la API
    path('api/', include(router_user.urls)), # Incluye rutas de la aplicación 'users
    path('api/', include('users.api.router')), # Otra forma de incluir rutas de 'users.api.router'
    path('api/', include(router_category.urls)),
    path('api/', include(router_product.urls)),
    path('api/', include(router_table.urls)),
    path('api/', include(router_orders.urls)),
    path('api/', include(router_payments.urls))
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)



#Swagger UI es una interfaz gráfica que permite ver y probar todos los endpoints de la API de forma interactiva.
#Uso: Ideal para probar la API directamente desde el navegador. Te permite ver todas las rutas, sus métodos
#(GET, POST, PUT, DELETE), y probarlas proporcionando los datos requeridos en cada solicitud.

#ReDoc también es una herramienta para visualizar la documentación de la API
#pero con un enfoque más estructurado y en un solo panel
#Uso: Es ideal para leer y revisar la documentación de la API. A diferencia de Swagger, 
#no permite probar los endpoints directamente, sino que proporciona una referencia completa para los desarrolladores y usuarios.