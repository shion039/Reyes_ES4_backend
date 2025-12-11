from django.contrib import admin

# Register your models here.
from reservasApp.models import *

class MesaAdmin(admin.ModelAdmin):
    list_display = ['numero_mesa', 'capacidad_personas_mesa']
    search_fields = ['numero_mesa']  # permite la busqueda por el numero de mesa


# Configuración para Reserva
class ReservaAdmin(admin.ModelAdmin):
    list_display = ['id', 'nombre_cliente_reserva', 'telefono_cliente_reserva', 'fecha_reserva', 
        'hora_reserva','cantidad_personas_reserva', 'estado',  'mesa_reservada']
    search_fields = ['nombre_cliente_reserva', 'telefono_cliente_reserva'] # permite la busqueda de la reserva por el nombre y telefono
    list_filter = ['estado', 'fecha_reserva']  # filtros rapidos
    
# Register your models here.
admin.site.register(Mesa, MesaAdmin)
admin.site.register(Reserva, ReservaAdmin)

