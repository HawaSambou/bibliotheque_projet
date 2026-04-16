# api/urls.py
from django.urls import include, path
from .views import AuteurListAPIView, AuteurDetailAPIView, LivreDetailView, LivreListCreateView
from .views import LivreViewSet, AuteurViewSet, EmpruntListCreateView, EmpruntDetailView 
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.routers import DefaultRouter
from .views import LivreViewSet, AuteurViewSet, EmpruntListCreateView, EmpruntDetailView

router = DefaultRouter()
router.register(r'livres', LivreViewSet)
router.register(r'auteurs', AuteurViewSet)

urlpatterns = [
    path('', include(router.urls)),
    
    # Auteurs
    path('auteurs/', AuteurListAPIView.as_view(), name='auteur-list'),
    path('auteurs/<int:pk>/', AuteurDetailAPIView.as_view(), name='auteurdetail'),
    # Livres
    path('livres/', LivreListCreateView.as_view(), name='livre-list'),
    path('livres/<int:pk>/', LivreDetailView.as_view(), name='livre-detail'),
    # Emprunts
    path('emprunts/', EmpruntListCreateView.as_view(), name='emprunt-list'),
    path('emprunts/<int:pk>/', EmpruntDetailView.as_view(), name='emprunt-detail'),

    # POST {username, password} → {access: '...', refresh: '...'}
    path('auth/token/', TokenObtainPairView.as_view(),name='token_obtain'),
    # POST {refresh: '...'} → {access: '...'}
    path('auth/token/refresh/', TokenRefreshView.as_view(),name='token_refresh'),
    ]
    
