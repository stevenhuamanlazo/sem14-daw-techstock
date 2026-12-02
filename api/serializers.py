from django.db import transaction
from rest_framework import serializers

from .models import Category, Product, StockMovement


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "description"]


class ProductSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)

    class Meta:
        model = Product
        fields = [
            "id", "sku", "name", "price", "stock",
            "category", "category_name", "created_at", "updated_at",
        ]


class StockMovementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockMovement
        fields = ["id", "product", "movement_type", "quantity", "note", "created_at"]

    @transaction.atomic
    def create(self, validated_data):
        product = Product.objects.select_for_update().get(
            pk=validated_data["product"].pk
        )
        quantity = validated_data["quantity"]
        if validated_data["movement_type"] == StockMovement.Type.OUT:
            if quantity > product.stock:
                raise serializers.ValidationError(
                    {"quantity": f"Stock insuficiente. Disponible: {product.stock}"}
                )
            product.stock -= quantity
        else:
            product.stock += quantity
        product.save(update_fields=["stock", "updated_at"])
        return super().create(validated_data)
