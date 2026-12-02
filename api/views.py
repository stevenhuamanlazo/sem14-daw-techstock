import csv

from django.db.models import F, Sum
from django.http import HttpResponse
from rest_framework import filters, mixins, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Category, Product, StockMovement
from .serializers import CategorySerializer, ProductSerializer, StockMovementSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.select_related("category")
    serializer_class = ProductSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "sku", "category__name"]
    ordering_fields = ["name", "price", "stock"]

    @action(detail=False, url_path="low-stock")
    def low_stock(self, request):
        products = self.get_queryset().filter(stock__lte=5)
        page = self.paginate_queryset(products)
        serializer = self.get_serializer(page, many=True)
        return self.get_paginated_response(serializer.data)

    @action(detail=False)
    def export(self, request):
        response = HttpResponse(content_type="text/csv; charset=utf-8")
        response["Content-Disposition"] = 'attachment; filename="inventario.csv"'
        response.write("\ufeff")
        writer = csv.writer(response, delimiter=";")
        writer.writerow(["SKU", "Producto", "Categoria", "Precio", "Stock"])

        def safe(text):
            # Evita que Excel interprete el texto como formula
            return "'" + text if text.startswith(("=", "+", "-", "@")) else text

        for p in self.filter_queryset(self.get_queryset()):
            writer.writerow([safe(p.sku), safe(p.name), safe(p.category.name),
                             p.price, p.stock])
        return response

    @action(detail=False)
    def summary(self, request):
        products = Product.objects.all()
        totals = products.aggregate(
            units=Sum("stock"), value=Sum(F("stock") * F("price"))
        )
        return Response({
            "total_products": products.count(),
            "total_units": totals["units"] or 0,
            "inventory_value": f"{totals['value'] or 0:.2f}",
            "low_stock_products": products.filter(stock__lte=5).count(),
        })


class StockMovementViewSet(mixins.CreateModelMixin, mixins.ListModelMixin,
                           mixins.RetrieveModelMixin, viewsets.GenericViewSet):
    queryset = StockMovement.objects.select_related("product")
    serializer_class = StockMovementSerializer
