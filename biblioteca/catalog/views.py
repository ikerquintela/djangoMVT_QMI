from django.http import Http404
from django.shortcuts import render

from . import services


def inici(request):
    context = {
        'missatge': 'Benvingut a la biblioteca!',
        'stats': services.obtenir_estadistiques(),
    }
    return render(request, 'inici.html', context)


def llista_llibres(request):
    categoria = request.GET.get('categoria', '')
    context = {
        'llibres': services.obtenir_tots_els_llibres(categoria),
        'categories': services.obtenir_categories(),
        'categoria_seleccionada': categoria,
    }
    return render(request, 'llista_llibres.html', context)


def detall_llibre(request, pk):
    llibre = services.obtenir_llibre(pk)
    if llibre is None:
        raise Http404("Llibre no trobat")
    return render(request, 'detall_llibre.html', {'llibre': llibre})


def llista_autors(request):
    mes_de_dos = request.GET.get('mes_de_dos') == '1'
    context = {
        'autors': services.obtenir_autors(mes_de_dos),
        'mes_de_dos': mes_de_dos,
    }
    return render(request, 'llista_autors.html', context)


def detall_autor(request, pk):
    try:
        autor = services.obtenir_autor(pk)
    except ValueError as error:
        raise Http404("Autor no trobat") from error
    return render(request, 'detall_autor.html', {'autor': autor})
