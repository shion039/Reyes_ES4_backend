from rest_framework import serializers
from reservasApp.models import Mesa, Reserva


class MesaSerializer(serializers.ModelSerializer):
    
    def validate_numero_mesa(self, value):   # validate es un metodo standar DRF(django rest framework)
        if value < 1 or value > 15:
            raise serializers.ValidationError("Solo se permite de la mesa N°1 a la N°15")
        return value
    
    class Meta:
        model = Mesa
        fields = '__all__'



class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'



        
