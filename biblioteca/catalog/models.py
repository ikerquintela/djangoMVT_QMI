from django.contrib.postgres.functions import TransactionNow
from django.db import models

class Llibre(models.Model):

    GENERE_CHOICES = [
        ('ficcio', 'Ficció'),
        ('no_ficcio', 'No ficció'),
        ('tecnic', 'Tècnic'),
        ('infantil', 'Infantil'),
    ]

    titol = models.CharField(max_length=200)
    autor = models.CharField(max_length=100)
    any_publicacio = models.PositiveSmallIntegerField()
    isbn = models.CharField(max_length=13, unique=True)
    pagines = models.PositiveIntegerField(default=0)
    descripcio = models.TextField(blank=True)
    genere = models.CharField(max_length=20, choices=GENERE_CHOICES)
    disponible = models.BooleanField(default=True)
    data_addicio = models.DateTimeField(db_default=TransactionNow())

    def __str__(self):
        return f'{self.titol} - {self.autor}'
