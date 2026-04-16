from django.shortcuts import get_object_or_404

from rest_framework import viewsets, generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.decorators import action

from .models import Auteur, Livre, Emprunt
from .premossions import EstProprietaireOuReadOnly
from .serializers import AuteurSerializer, LivreSerializer, LivreDetailSerializer, EmpruntSerializer

# ─── Vues Emprunt ─────────────────────────────────────────────
class EmpruntListCreateView(generics.ListCreateAPIView):
    queryset = Emprunt.objects.all()
    serializer_class = EmpruntSerializer

class EmpruntDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Emprunt.objects.all()
    serializer_class = EmpruntSerializer

# ─── Vues Livre ──────────────────────────────────────────────
class LivreListCreateView(generics.ListCreateAPIView):
    queryset = Livre.objects.all().select_related('auteur')
    serializer_class = LivreSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        serializer.save(cree_par=self.request.user)

class LivreDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Livre.objects.all()

    def get_serializer_class(self):
        if self.request.method == 'GET':
            return LivreDetailSerializer
        return LivreSerializer

class LivreViewSet(viewsets.ModelViewSet):
    queryset = Livre.objects.all()
    serializer_class = LivreSerializer
    permission_classes = [EstProprietaireOuReadOnly]

    def get_permissions(self):
        if self.action == 'list':
            return [AllowAny()]
        if self.action in ['create', 'update', 'destroy']:
            return [IsAuthenticated()]
        return super().get_permissions()

    def perform_create(self, serializer):
        serializer.save(cree_par=self.request.user)

# ─── Vues Auteur ─────────────────────────────────────────────
class AuteurListAPIView(APIView):
    def get(self, request):
        auteurs = Auteur.objects.all()
        serializer = AuteurSerializer(auteurs, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = AuteurSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class AuteurDetailAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Auteur, pk=pk)

    def get(self, request, pk):
        auteur = self.get_object(pk)
        serializer = AuteurSerializer(auteur)
        return Response(serializer.data)

    def put(self, request, pk):
        auteur = self.get_object(pk)
        serializer = AuteurSerializer(auteur, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        auteur = self.get_object(pk)
        serializer = AuteurSerializer(auteur, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        auteur = self.get_object(pk)
        auteur.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

class AuteurViewSet(viewsets.ModelViewSet):
    queryset = Auteur.objects.all()
    serializer_class = AuteurSerializer

    @action(detail=True, methods=['get'], url_path='livres')
    def livres(self, request, pk=None):
        auteur = self.get_object()
        livres = auteur.livres.all()
        serializer = LivreSerializer(livres, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def stats(self, request):
        data = {
            'total_auteurs': Auteur.objects.count(),
            'total_livres': Livre.objects.count(),
            'nationalites': list(Auteur.objects.values_list('nationalite', flat=True).distinct()),
        }
        return Response(data)