# api/admin.py — Enregistrer les modèles dans l'interface admin
from django.contrib import admin
from .models import Auteur, Livre
from .models import Emprunt

@admin.register(Auteur)
class AuteurAdmin(admin.ModelAdmin):
    list_display = ['nom', 'nationalite', 'date_creation']
    search_fields = ['nom', 'nationalite']
@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display = ['titre', 'auteur', 'annee_publication', 'categorie','disponible']
    list_filter = ['categorie', 'disponible']
    search_fields = ['titre', 'isbn']



@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'livre', 'date_emprunt', 'date_retour_prevue', 'rendu']
    list_filter = ['rendu']
    search_fields = ['utilisateur__username', 'livre__titre']


# Register your models here.
