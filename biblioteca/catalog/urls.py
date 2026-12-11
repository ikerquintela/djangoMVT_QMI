from django.urls import path
from . import views

urlpatterns = [
    path('', views.inici, name='inici'),
    path('llibres/', views.llista_llibres, name='llista_llibres'),
]
