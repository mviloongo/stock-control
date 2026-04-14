from django.db import models


class Produit(models.Model):
    nom = models.CharField(max_length=100)
    prix = models.IntegerField()
    stock = models.IntegerField(default=0)

    def __str__(self):
        return self.nom


class MouvementStock(models.Model):
    TYPE_CHOICES = (
        ('entree', 'Entrée'),
        ('sortie', 'Sortie'),
        ('inventaire', 'Inventaire'),
    )

    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    quantite = models.IntegerField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.produit.nom} - {self.type} - {self.quantite}"