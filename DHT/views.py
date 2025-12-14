from django.shortcuts import render
from .models import Dht11
from django.utils import timezone
import csv
from django.http import HttpResponse, JsonResponse
import datetime




# Récupérer toutes les valeurs pour les graphiques (JSON)
def chart_data(request):
    dht = Dht11.objects.all()
    data = {
        'temps': [Dt.dt for Dt in dht],
        'temperature': [Temp.temp for Temp in dht],
        'humidity': [Hum.hum for Hum in dht]
    }
    return JsonResponse(data)

# Valeurs du dernier jour (JSON)
def chart_data_jour(request):
    now = timezone.now()
    last_24_hours = now - datetime.timedelta(hours=24)
    dht = Dht11.objects.filter(dt__range=(last_24_hours, now))
    data = {
        'temps': [Dt.dt for Dt in dht],
        'temperature': [Temp.temp for Temp in dht],
        'humidity': [Hum.hum for Hum in dht]
    }
    return JsonResponse(data)

# Valeurs de la semaine (JSON)
def chart_data_semaine(request):
    date_debut_semaine = timezone.now().date() - datetime.timedelta(days=7)
    dht = Dht11.objects.filter(dt__gte=date_debut_semaine)
    data = {
        'temps': [Dt.dt for Dt in dht],
        'temperature': [Temp.temp for Temp in dht],
        'humidity': [Hum.hum for Hum in dht]
    }
    return JsonResponse(data)

# Valeurs du dernier mois (JSON)
def chart_data_mois(request):
    date_debut_mois = timezone.now().date() - datetime.timedelta(days=30)
    dht = Dht11.objects.filter(dt__gte=date_debut_mois)
    data = {
        'temps': [Dt.dt for Dt in dht],
        'temperature': [Temp.temp for Temp in dht],
        'humidity': [Hum.hum for Hum in dht]
    }
    return JsonResponse(data)

def dashboard_view(request):
    return render(request, 'dashboard.html')
def graph_temp_view(request):
    return render(request, 'graph_temp.html')

def graph_hum_view(request):
    return render(request, 'graph_hum.html')

