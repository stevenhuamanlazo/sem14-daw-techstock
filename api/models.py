from decimal import Decimal

from django.core.validators import MinValueValidator
from django.db import models


class Category(models.Model):
    name = models.CharField("nombre", max_length=80, unique=True)
    description = models.CharField("descripción", max_length=200, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(models.Model):
    sku = models.CharField("SKU", max_length=30, unique=True)
    name = models.CharField("nombre", max_length=120)
    price = models.DecimalField(
        "precio", max_digits=10, decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    stock = models.PositiveIntegerField("stock", default=0)
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name="products"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return f"{self.sku} - {self.name}"


class StockMovement(models.Model):
    class Type(models.TextChoices):
        IN = "IN", "Entrada"
        OUT = "OUT", "Salida"

    product = models.ForeignKey(
        Product, on_delete=models.PROTECT, related_name="movements"
    )
    movement_type = models.CharField("tipo", max_length=3, choices=Type.choices)
    quantity = models.PositiveIntegerField(
        "cantidad", validators=[MinValueValidator(1)]
    )
    note = models.CharField("nota", max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.movement_type} {self.quantity} - {self.product.sku}"
