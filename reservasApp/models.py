from django.db import models

class Mesa(models.Model):
    numero_mesa = models.IntegerField(unique=True)
    capacidad_personas_mesa = models.IntegerField()

    def __str__(self):
        return f"Numero de Mesa {self.numero_mesa} (Capacidad de la Mesa: {self.capacidad_personas_mesa})"


class Reserva(models.Model):

    ESTADOS = [
        ("RESERVADO", "Reservado"),
        ("COMPLETADA", "Completada"),
        ("ANULADA", "Anulada"),
        ("NO_ASISTEN", "No asisten"),
    ]
    nombre_cliente_reserva = models.CharField(max_length=200) # por si es una empresa
    telefono_cliente_reserva = models.CharField(max_length=15)
    fecha_reserva = models.DateField()
    hora_reserva = models.TimeField()
    cantidad_personas_reserva = models.IntegerField()
    estado = models.CharField(
        max_length=30,
        choices=ESTADOS,
        default="RESERVADO"
    )
    mesa_reservada = models.ForeignKey(Mesa, on_delete=models.CASCADE)
    observacion_reserva = models.TextField(blank=True, null=True) # con null puede quedar campo vacio en bd y blank puede quedar campo vacio en serializer y form

    def __str__(self):
        return f"Mesa Reservada {self.id} - {self.nombre_cliente_reserva} (Numero de Mesa {self.mesa_reservada.numero_mesa})"
    

