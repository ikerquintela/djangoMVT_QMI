from django.urls import path
from . import views

urlpatterns = [
    path('', views.inici, name='inici'),
    path('llibres/', views.llista_llibres, name='llista_llibres'),
    path('llibres/<int:pk>/', views.detall_llibre, name='detall_llibre'),
    path('autors/', views.llista_autors, name='llista_autors'),
    path('autors/<int:pk>/', views.detall_autor, name='detall_autor'),
]
