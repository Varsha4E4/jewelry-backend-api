from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend

from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer
from .filters import ProductFilter
from .permissions import IsAdminOrReadOnly

SORT_OPTIONS = {
    'latest': '-created_at',
    'price_low': 'price',
    'price_high': '-price',
    'popularity': '-rating',
}


class ProductListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/products/  -> list all products (supports filters + sorting)
    POST /api/products/  -> create a new product (admin only)
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [DjangoFilterBackend]
    filterset_class = ProductFilter

    def get_queryset(self):
        queryset = super().get_queryset()
        sort = self.request.query_params.get('sort')
        if sort in SORT_OPTIONS:
            queryset = queryset.order_by(SORT_OPTIONS[sort])
        return queryset


class ProductDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET    /api/products/<id>/  -> fetch single product
    PUT    /api/products/<id>/  -> update product (admin only)
    DELETE /api/products/<id>/  -> delete product (admin only)
    """
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAdminOrReadOnly]


class CategoryListCreateView(generics.ListCreateAPIView):
    """
    GET  /api/categories/  -> list all categories
    POST /api/categories/  -> create a category (admin only)
    """
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]


class CategoryProductsView(generics.ListAPIView):
    """
    GET /api/categories/<id>/products/ -> products belonging to one category
    """
    serializer_class = ProductSerializer

    def get_queryset(self):
        category_id = self.kwargs['pk']
        return Product.objects.filter(category_id=category_id)

class CategoryDetailView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [IsAdminOrReadOnly]