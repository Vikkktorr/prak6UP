from django.shortcuts import render
from .serializers import *
from rest_framework import viewsets, filters
from products_app.models import *
from .permission import *

class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']

class BrandViewSet(viewsets.ModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'country', 'description']

class FishTypeViewSet(viewsets.ModelViewSet):
    queryset = FishType.objects.all()
    serializer_class = FishTypeSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'description']

class SupplierViewSet(viewsets.ModelViewSet):
    queryset = Supplier.objects.all()
    serializer_class = SupplierSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'phone', 'email', 'address']

class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [filters.SearchFilter]
    search_fields = ['status']

class PosOrderViewSet(viewsets.ModelViewSet):
    queryset = Pos_order.objects.all()
    serializer_class = PosOrderSerializer
    permission_classes = [CustomPermissions]
    pagination_class = PaginationPage
    filter_backends = [filters.SearchFilter]
    search_fields = ['product__name']
