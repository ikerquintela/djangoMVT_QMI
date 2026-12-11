from django.shortcuts import render

from . import services
from .models import Llibre


def inici(request):
    context = {
        'missatge': 'Benvingut a la biblioteca!',
        'stats': services.obtenir_estadistiques(),
    }
    return render(request, 'inici.html', context)


def llista_llibres(request):
    genere = request.GET.get('genere', '')
    if genere:
        llibres = services.obtenir_llibres_per_genere(genere)
    else:
        llibres = services.obtenir_tots_els_llibres()

    context = {
        'llibres': llibres,
        'generes': Llibre.GENERE_CHOICES,
        'genere_seleccionat': genere,
    }
    return render(request, 'llista_llibres.html', context)
