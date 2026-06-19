from rest_framework import serializers
from products_app.models import *

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = [
            "name",
            "description"
        ]

class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = [
            "name",
            "country",
            "description",
            "photo"
        ]

class FishTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = FishType
        fields = [
            "name",
            "description"
        ]

class ProductSerializer(serializers.ModelSerializer):
    price = serializers.DecimalField(label="Цена", max_digits=10, decimal_places=2)

    class Meta:
        model = Product
        fields = [
            "name",
            "description",
            "price",
            "in_stock",
            "photo",
            "category",
            "brand",
            "fish_types",
            "suppliers"
        ]

class SupplierSerializer(serializers.ModelSerializer):
    class Meta:
        model = Supplier
        fields = [
            "name",
            "phone",
            "email",
            "address"
        ]

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = [
            "user",
            "status",
            "products"
        ]

class PosOrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pos_order
        fields = [
            "order",
            "product",
            "count",
            "discount"
        ]