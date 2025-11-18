from django.urls import path
from . import views

app_name = 'analisis_estadistico'

urlpatterns = [
    path('', views.index, name='index'),
    path('analizar/', views.analizar, name='analizar'),
    path('ejemplo/', views.ejemplo, name='ejemplo'),
]



