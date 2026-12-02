from django.urls import path
from . import views

urlpatterns = [
    path('list_all', views.list, name='list_all'),
]