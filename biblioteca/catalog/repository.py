# catalog/repository.py
from django.db.models import Count

from .models import Llibre, Autor, Categoria

def get_all_llibres(categoria=''):
    llibres = Llibre.objects.select_related('autor').prefetch_related('categories')
    if categoria:
        llibres = llibres.filter(categories__nom=categoria)
    return llibres

def get_all_categories():
    return Categoria.objects.all()

def get_llibre_by_id(pk):
    try:
        return Llibre.objects.select_related('autor').prefetch_related('categories').get(id=pk)
    except Llibre.DoesNotExist:
        return None

def get_llibres_by_autor(autor_id):
    return Llibre.objects.filter(autor_id=autor_id).select_related('autor')

def get_all_autors(mes_de_dos=False):
    autors = Autor.objects.annotate(total_llibres=Count('llibres'))
    if mes_de_dos:
        autors = autors.filter(total_llibres__gt=2)
    return autors.order_by('-total_llibres', 'cognom', 'nom', 'pk')

def get_autor_by_id(pk):
    try:
        return Autor.objects.get(id=pk)
    except Autor.DoesNotExist:
        return None
