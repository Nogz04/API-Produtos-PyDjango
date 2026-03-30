from rest_framework import viewsets
from .serializers import ProductSerializer
from .models import Product
from rest_framework.permissions import IsAuthenticatedOrReadOnly

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

# Configurações de Filtro e Busca
    filterset_fields = ['price']          # Permite filtrar exato: ?price=99.90
    search_fields = ['name', 'description'] # Permite buscar texto: ?search=teclado
    ordering_fields = ['price', 'created_at'] # Permite ordenar: ?ordering=-price


    # Configurações de Permissão
    permission_classes = [IsAuthenticatedOrReadOnly]

    # Read Only: Se a requisição for de "leitura" 
    # (GET, HEAD, OPTIONS), ela permite o acesso para qualquer pessoa (público).
    
    # Is Authenticated: Se a requisição for de "escrita" 
    # (POST, PUT, PATCH, DELETE), ela exige que o usuário esteja logado com um Token JWT válido.