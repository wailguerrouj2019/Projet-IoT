from .models import Dht11
from .serializers import DHT11serialize
from rest_framework.decorators import api_view
from rest_framework import status
from rest_framework.response import Response
from django.core.mail import send_mail
from django.conf import settings


@api_view(["GET", "POST"])
def Dlist(request):
    if request.method == "GET":
        all_data = Dht11.objects.all()
        data_ser = DHT11serialize(all_data, many=True)
        return Response(data_ser.data)

    elif request.method == "POST":
        serial = DHT11serialize(data=request.data)
        if serial.is_valid():
            # On sauvegarde la donnée envoyée par le capteur
            instance = serial.save()

            # Récupérer la dernière température
            derniere_temperature = instance.temp
            print("Dernière température :", derniere_temperature)

            # Condition d’alerte
            if derniere_temperature > 10:
                subject = 'Alerte Température'
                message = (
                    "La température dépasse le seuil de 10°C.\n"
                    "Veuillez intervenir immédiatement pour vérifier et corriger la situation."
                )
                email_from = settings.EMAIL_HOST_USER
                recipient_list = ['wailguerrouj@gmail.com']  # Change si tu veux

                send_mail(subject, message, email_from, recipient_list)

            return Response(serial.data, status=status.HTTP_201_CREATED)

        else:
            return Response(serial.errors, status=status.HTTP_400_BAD_REQUEST)
