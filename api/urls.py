from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductViewSet # Importa a ViewSet que criamos
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# Criamos o Router específico para este App
router = DefaultRouter()

# Registramos a rota 'products' vinculada ao ProductViewSet
router.register(r'products', ProductViewSet, basename='product')

# Definimos a lista de URLs que este App exporta
urlpatterns = [

    # Rota para obter o token (Login)
    path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # Rota para renovar o token (Refresh)
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    path('', include(router.urls)), # Inclui todas as rotas geradas pelo router na raiz deste arquivo

]