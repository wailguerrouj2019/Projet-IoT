from django.urls import path
from . import views
from . import api  # importer le fichier api.py


urlpatterns = [
   
    path('api/', api.Dlist, name='json'),
   
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('graph_temp/', views.graph_temp_view, name='graph_temp'),
    path('graph_hum/', views.graph_hum_view, name='graph_hum'),
]
