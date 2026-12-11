# catalog/repository.py
from .models import Llibre

def get_all_llibres():
    return Llibre.objects.all().order_by('titol')

def get_disponibles():
    return Llibre.objects.filter(disponible=True)

def get_by_genere(genere):
    return get_all_llibres().filter(genere=genere)
