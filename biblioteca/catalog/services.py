# catalog/services.py
from . import repository

def obtenir_tots_els_llibres():
    return repository.get_all_llibres()

def obtenir_llibres_per_genere(genere):
    return repository.get_by_genere(genere)

def obtenir_estadistiques():
    tots = repository.get_all_llibres() # S'obtenen tots els llibres
    total = tots.count() # Es mostra la quantitat de llibres a la base de dades
    disponibles = repository.get_disponibles().count() # Dels llibres que hi ha a la BD es demana saber quants estan disponibles.
    return {
        'total': total,
        'disponibles': disponibles,
        'no_disponibles': total - disponibles,
    }
