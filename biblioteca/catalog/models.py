from django.db import models
from django.contrib.postgres.functions import TransactionNow

class Autor(models.Model):
    nom = models.CharField(max_length=100)
    cognom = models.CharField(max_length=100)
    nacionalitat = models.CharField(max_length=50, blank=True)
    data_naixement = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.nom} {self.cognom}"

    class Meta:
        ordering = ['cognom', 'nom']


class Categoria(models.Model):
    nom = models.CharField(max_length=50, unique=True)
    descripcio = models.TextField(blank=True)

    def __str__(self):
        return self.nom

    class Meta:
        ordering = ['nom']


class Llibre(models.Model):

    class Estat(models.TextChoices):
        DISPONIBLE = 'disponible', 'Disponible'
        PRESTAT = 'prestat', 'Prestat'
        RESERVAT = 'reservat', 'Reservat'
        BAIXA = 'baixa', 'Baixa'

    titol = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13, unique=True)
    any_publicacio = models.IntegerField()
    pagines = models.PositiveIntegerField(default=0)
    estat = models.CharField(max_length=20, choices=Estat.choices, default=Estat.DISPONIBLE)
    data_addicio = models.DateTimeField(db_default=TransactionNow())
    exemplars = models.PositiveIntegerField(null=True, blank=True)

    autor = models.ForeignKey(
        Autor,
        on_delete=models.PROTECT,
        related_name='llibres'
    )

    categories = models.ManyToManyField(
        Categoria,
        blank=True,
        related_name='llibres'
    )

    def __str__(self):
        return f"{self.titol} ({self.autor})"

    class Meta:
        ordering = ['titol']