from rest_framework import serializers
from .models import Auteur, Livre, Tag, Emprunt

class AuteurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Auteur
        fields = '__all__'


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = '__all__'


class LivreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livre
        fields = '__all__'


class LivreDetailSerializer(serializers.ModelSerializer):
    auteur = AuteurSerializer()
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Livre
        fields = '__all__'


class EmpruntSerializer(serializers.ModelSerializer):
    class Meta:
        model = Emprunt
        fields = '__all__'