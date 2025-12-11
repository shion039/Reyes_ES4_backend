"""
URL configuration for apiReservas project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path
from reservasApp.views import *


urlpatterns = [
    path('admin/', admin.site.urls), 
    path('mesas/', lista_mesas.as_view(), name='lista_mesas'),
    path('mesas/<int:pk>/', detalle_mesa.as_view(), name='detalle_mesa'),
    path('reservas/', lista_reservas.as_view(), name='lista_reservas'),
    path('reservas/<int:pk>/', detalle_reserva.as_view(), name='detalle_reserva')
]
