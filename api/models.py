from django.db import models
from django.contrib.auth.models import User

# ─── MODELE AUTEUR ─────────────────────────────────────
class Auteur(models.Model):
    nom = models.CharField(max_length=200)
    biographie = models.TextField(blank=True, null=True)
    nationalite = models.CharField(max_length=100, blank=True, default='')
    date_creation = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nom

    class Meta:
        ordering = ['nom']


# ─── MODELE TAG ─────────────────────────────────────
class Tag(models.Model):
    nom = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nom


# ─── MODELE LIVRE ─────────────────────────────────────
class Livre(models.Model):
    CATEGORIES = [
        ('roman', 'Roman'),
        ('essai', 'Essai'),
        ('poesie', 'Poésie'),
        ('bd', 'BD'),
        ('science', 'Science'),
        ('histoire', 'Histoire'),
    ]

    titre = models.CharField(max_length=300)
    isbn = models.CharField(max_length=17, unique=True)
    annee_publication = models.IntegerField()
    categorie = models.CharField(max_length=20, choices=CATEGORIES, default='roman')

    auteur = models.ForeignKey(Auteur, on_delete=models.CASCADE, related_name='livres')

    disponible = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)

    tags = models.ManyToManyField(Tag, blank=True, related_name='livres')

    def __str__(self):
        return self.titre


# ─── MODELE EMPRUNT ─────────────────────────────────────
class Emprunt(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE, related_name='emprunts')
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, related_name='emprunts')

    date_emprunt = models.DateField(auto_now_add=True)
    date_retour_prevue = models.DateField()

    rendu = models.BooleanField(default=False)
    date_retour = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.utilisateur.username} - {self.livre.titre}"

    class Meta:
        ordering = ['-date_emprunt']