from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializers import MesaSerializer, ReservaSerializer
from rest_framework import generics  # cuando se aplica el generics entrega en formato hmtl form



################### mesas ########################

class lista_mesas(generics.ListCreateAPIView):
    queryset = Mesa.objects.all()  
    serializer_class = MesaSerializer


class detalle_mesa(generics.RetrieveUpdateDestroyAPIView):
    queryset = Mesa.objects.all()   
    serializer_class = MesaSerializer


################### reservas #####################

class lista_reservas(generics.ListCreateAPIView):
    queryset = Reserva.objects.all().order_by('fecha_reserva', 'hora_reserva')
    serializer_class = ReservaSerializer


class detalle_reserva(generics.RetrieveUpdateDestroyAPIView):
    queryset = Reserva.objects.all()
    serializer_class = ReservaSerializer






################### inicio ###############
#
#
#@api_view(['GET'])
#def inicio(request):
#    return Response({"mns": "API RESERVAS"})
#
#
################ mesas #######################################################
#@api_view(['GET', 'POST'])
#def lista_mesas(request):    # listado de las mesas 
#
#    if request.method == 'GET':
#        mesas = Mesa.objects.all()   # se obtienen todas las mesas 
#        serializer = MesaSerializer(mesas, many=True)
#        return Response(serializer.data)
#
#
#    if request.method == 'POST':     # se crear una nueva mesa 
#        serializer = MesaSerializer(data=request.data)
#        if serializer.is_valid():
#            serializer.save()
#            return Response(serializer.data, status=status.HTTP_201_CREATED)
#        
#        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
#@api_view(['GET', 'PUT', 'DELETE'])    
#def detalle_mesa(request, pk):   # detalle que tiene una mesa 
#    try:
#        mesa = Mesa.objects.get(pk=pk) 
#    except Mesa.DoesNotExist:
#        return Response( status=status.HTTP_404_NOT_FOUND)
#
#    
#    if request.method == 'GET':   # getr para obtener una mesa en especifico 
#        serializer = MesaSerializer(mesa)
#        return Response(serializer.data)
#
#   
#    if request.method == 'PUT':   # actualizar los datos de una mesa 
#        serializer = MesaSerializer(mesa, data=request.data)
#        if serializer.is_valid():
#            serializer.save()
#            return Response(serializer.data)
#
#        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
#    if request.method == 'DELETE':   # eliminar una mesa 
#        mesa.delete()
#        return Response(status=status.HTTP_204_NO_CONTENT)
#    
#####################  reservas   ####################################
#
#
#@api_view(['GET', 'POST'])
#def lista_reservas(request):  # listado de reservas   
#
#    if request.method == 'GET':
#        reservas = Reserva.objects.all()
#        serializer = ReservaSerializer(reservas, many=True)
#        return Response(serializer.data)
#
#    if request.method == 'POST':
#        serializer = ReservaSerializer(data=request.data)
#        if serializer.is_valid():
#            serializer.save()
#            return Response(serializer.data, status=status.HTTP_201_CREATED)
#        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#
#@api_view(['GET', 'PUT', 'DELETE'])
#def detalle_reserva(request, pk):
#
#    try:
#        reserva = Reserva.objects.get(pk=pk)
#    except Reserva.DoesNotExist:
#        return Response( status=status.HTTP_404_NOT_FOUND) # no se encuentra la reserva 
#
#    if request.method == 'GET':
#        serializer = ReservaSerializer(reserva)
#        return Response(serializer.data)
#
#    if request.method == 'PUT':
#        serializer = ReservaSerializer(reserva, data=request.data)
#        if serializer.is_valid():
#            serializer.save()
#            return Response(serializer.data)
#
#        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
#
#    if request.method == 'DELETE':
#        reserva.delete()
#        return Response(status=status.HTTP_204_NO_CONTENT)
#
#
#
#################### url ##################

#
#from django.contrib import admin
#from django.urls import path
#from reservasApp.views import inicio, lista_mesas, detalle_mesa, lista_reservas, detalle_reserva
#
#
#urlpatterns = [
#    path('', inicio, name='inicio'),
#    path('admin/', admin.site.urls),
#    path('mesas/', lista_mesas, name='lista_mesas'),
#    path('mesas/<int:pk>/', detalle_mesa, name='detalle_mesa'),
#    path('reservas/', lista_reservas, name='lista_reservas'),
#    path('reservas/<int:pk>/', detalle_reserva, name='detalle_reserva'),
#]
#