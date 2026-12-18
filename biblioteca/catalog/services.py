# catalog/services.py
from . import repository

def obtenir_tots_els_llibres(categoria=''):
    return repository.get_all_llibres(categoria)

def obtenir_categories():
    return repository.get_all_categories()

def obtenir_llibre(pk):
    return repository.get_llibre_by_id(pk)

def obtenir_autors(mes_de_dos=False):
    return repository.get_all_autors(mes_de_dos)

def obtenir_autor(pk):
    autor = repository.get_autor_by_id(pk)
    if autor is None:
        raise ValueError(f"Autor amb id {pk} no trobat")
    return autor

# Mètode complex per veure l'ús del service i que no es podria fer en repository amb una consulta normal.
def obtenir_estadistiques():
    tots = repository.get_all_llibres()
    # count() fa un SELECT COUNT(*) a la BD, sense carregar els llibres
    total = tots.count()
    # filter() afegeix un WHERE estat = 'disponible' i després es compten
    disponibles = tots.filter(estat='disponible').count()

    # Diccionari {nom de la categoria: nombre de llibres}
    # ex: {'novel·la':3, 'Fantasia': 2}
    per_categoria = {}
    # Es recorre cada llibre (aquí sí que es carreguen els llibres de la BD)
    for llibre in tots:
        # categories és un ManyToMany: un llibre pot tenir diverses categories.
        # .all() retorna les categories d'aquest llibre
        for cat in llibre.categories.all():
            # get(clau, 0): si la categoria encara no és al diccionari, comença a 0.
            # Després se li suma 1 perquè aquest llibre és d'aquesta categoria
            per_categoria[cat.nom] = per_categoria.get(cat.nom, 0) + 1
    # Es retorna un diccionari que la vista pot passar directament com a context
    # a la plantilla: {{ total }}, {{ disponibles }}, {{ per_categoria }}
    return {
        'total': total,
        'disponibles': disponibles,
        'no_disponibles': total - disponibles,
        'per_categoria': per_categoria,
    }
