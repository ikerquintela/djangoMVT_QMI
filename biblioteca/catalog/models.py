from django.db import models

class Llibre(models.Model):

    GENERE_CHOICES = [
        ('ficcio', 'Ficció'),
        ('no_ficcio', 'No ficció'),
        ('tecnic', 'Tècnic'),
        ('infantil', 'Infantil'),
    ]

    titol = models.CharField(max_length=200)
    autor = models.CharField(max_length=150)
    any_publicacio = models.PositiveIntegerField()
    isbn = models.CharField(max_length=13, unique=True)
    genere = models.CharField(max_length=20, choices=GENERE_CHOICES)
    disponible = models.BooleanField(default=True)

    def __str__(self):
        return self.titol